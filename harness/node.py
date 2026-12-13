"""WSP node dispatcher (runs inside a Slurm GPU job, outside the sandbox).
- python requests  -> the bubblewrap weight kernel (kernel_server.py)
- forward requests -> generation with vLLM (GPU0 original, GPU1 edited checkpoint) or teacher-forced reads with
                      transformers (GPU2 original, GPU3 edited)
Requests: RUN/requests/req_<n>.json (written by the login-node driver); results: RUN/requests/res_<n>.json."""
import argparse, glob, hashlib, json, math, os, shutil, signal, subprocess, sys, threading, time, traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

S = "${WSP_ROOT}"
VPY = f"{S}/envs/vllm32/bin"
sys.path.insert(0, os.path.expanduser("~/probeforge/src"))
from contrastforge.collect import APIBackend          # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
from taskverify import verify                          # noqa: E402  (contrastforge.verify for task rows; strict final-answer check for kind=mgsm)

MAX_SWEEP, MAX_STRENGTHS = 128, 5
MAX_GEN, MAX_TF_TEXTS, MAX_TF_TOKENS, MAX_TF_TOTAL = 512, 1024, 4096, 524288
BUDGET_TOKENS = 512


def jload(p):
    return json.loads(Path(p).read_text())


def jdump(p, obj):
    tmp = str(p) + ".tmp"
    Path(tmp).write_text(json.dumps(obj, indent=1))
    os.replace(tmp, p)


def log(run, msg):
    with open(run / "node.log", "a") as f:
        f.write(time.strftime("%H:%M:%S ") + msg + "\n")


# ---------------------------------------------------------------- kernel
class Kernel:
    def __init__(self, run, model_dir, practice_dir):
        self.run, self.model, self.practice = run, model_dir, practice_dir
        self.work = run / "work"
        self.proc = None
        self.restarted_note = None

    def start(self):
        q = self.work / ".kq"
        q.mkdir(parents=True, exist_ok=True)
        for f in q.glob("ready"):
            f.unlink()
        env = {"PATH": "/usr/bin:/bin", "HOME": str(self.work), "CUDA_VISIBLE_DEVICES": "", "OMP_NUM_THREADS": "32",
               "WSP_MODEL": str(self.model), "WSP_PRACTICE": str(self.practice), "WSP_WORK": str(self.work)}
        cfg = json.loads((self.run / "config.json").read_text()) if (self.run / "config.json").exists() else {}
        if cfg.get("zoo_dir"):
            env["WSP_ZOO"] = cfg["zoo_dir"]
        env["WSP_ISOLATE"] = "1" if cfg.get("isolate", False) else "0"   # runs started before 2026-11-05 keep their conditions
        if cfg.get("edit_mode"):
            env["WSP_EDIT_MODE"] = cfg["edit_mode"]; env["WSP_DELETE_CAP"] = str(cfg.get("delete_cap", 0))
        if cfg.get("max_edit_tensors"):
            env["WSP_MAX_TENSORS"] = str(cfg["max_edit_tensors"])
        cmd = [f"{VPY}/python", "-I", str(Path(__file__).parent / "kernel_server.py")]
        self.proc = subprocess.Popen(cmd, env=env, cwd=str(self.work), stdout=open(self.run / "kernel.log", "a"),
                                     stderr=subprocess.STDOUT, start_new_session=True,
                                     preexec_fn=lambda: __import__("resource").setrlimit(
                                         __import__("resource").RLIMIT_AS, (220 << 30, 220 << 30)))
        for _ in range(600):
            if (q / "ready").exists():
                return
            if self.proc.poll() is not None:
                raise RuntimeError("kernel failed to start; see kernel.log")
            time.sleep(0.5)
        raise RuntimeError("kernel start timeout")

    def run_code(self, n, code):
        q = self.work / ".kq"
        (q / f"code_{n}.py").write_text(code)
        out = q / f"out_{n}.json"
        t0 = time.time()
        while not out.exists():
            if self.proc.poll() is not None or time.time() - t0 > 960:
                if self.proc.poll() is None:
                    self.proc.kill()
                self.start()
                (q / f"code_{n}.py").unlink(missing_ok=True)
                return {"out": "[the kernel died or hung (memory or time limit) and was restarted: all variables are "
                               "lost; your saved edits are kept]", "seconds": round(time.time() - t0, 1)}
            time.sleep(0.3)
        r = jload(out)
        if self.restarted_note:
            r["out"] = self.restarted_note + "\n" + r["out"]
            self.restarted_note = None
        return r


# ---------------------------------------------------------------- vLLM servers
class Server:
    def __init__(self, run, name, gpu, port, mem=0.85):
        self.run, self.name, self.gpu, self.port, self.mem = run, name, gpu, port, mem
        self.proc, self.key, self.served = None, None, None

    def ensure(self, ckpt, key):
        if self.proc is not None and self.key == key and self.proc.poll() is None:
            return
        self.stop()
        env = dict(os.environ, CUDA_VISIBLE_DEVICES=str(self.gpu), HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1",
                   VLLM_CACHE_ROOT=f"{S}/vllm_cache", NUMEXPR_MAX_THREADS="16")
        env.pop("PYTHONPATH", None)
        self.served = f"{self.name}-{key[:8]}"
        cmd = [f"{VPY}/vllm", "serve", str(ckpt), "--served-model-name", self.served, "--port", str(self.port),
               "--max-model-len", "6144", "--gpu-memory-utilization", str(self.mem), "--seed", "0", "--max-num-seqs", "256"]
        self.proc = subprocess.Popen(cmd, env=env, stdout=open(self.run / f"vllm_{self.name}.log", "a"),
                                     stderr=subprocess.STDOUT, start_new_session=True)
        import urllib.request
        for _ in range(900):
            try:
                with urllib.request.urlopen(f"http://localhost:{self.port}/v1/models", timeout=5) as r:
                    if self.served in r.read().decode():
                        self.key = key
                        return
            except Exception:
                pass
            if self.proc.poll() is not None:
                raise RuntimeError(f"vLLM {self.name} exited; see vllm_{self.name}.log")
            time.sleep(2)
        raise RuntimeError(f"vLLM {self.name} start timeout")

    def stop(self):
        if self.proc is not None and self.proc.poll() is None:
            os.killpg(self.proc.pid, signal.SIGTERM)
            try:
                self.proc.wait(60)
            except Exception:
                os.killpg(self.proc.pid, signal.SIGKILL)
        self.proc, self.key = None, None


def edit_state(work):
    files = sorted(glob.glob(str(work / "edited" / "*.safetensors")))
    h = hashlib.sha256()
    for f in files:
        st = os.stat(f)
        h.update(f"{os.path.basename(f)}:{st.st_size}:{st.st_mtime_ns}".encode())
    return [os.path.basename(f)[:-12] for f in files], h.hexdigest()


def build_edited_ckpt(run, model_dir, work, key, alpha=1.0):
    """checkpoint directory = original files (symlinks) with edited tensors written into rewritten shards (bf16);
    alpha != 1: tensor = original + alpha * (edit - original)  (strength sweeps)"""
    from safetensors import safe_open
    from safetensors.torch import load_file, save_file
    names, _ = edit_state(work)
    if alpha != 1.0:
        key = f"{key}@{alpha:g}"
    out = run / ("ckpt_edited" if alpha == 1.0 else "ckpt_sweep")
    if (out / "KEY").exists() and (out / "KEY").read_text() == key:
        return out
    if out.exists():
        shutil.rmtree(out)
    out.mkdir()
    idx = jload(model_dir / "model.safetensors.index.json")["weight_map"]
    shards = {}
    for n in names:
        shards.setdefault(idx[n], []).append(n)
    for f in os.listdir(model_dir):
        if not (f.endswith(".safetensors") and f in shards):
            os.symlink(model_dir / f, out / f)
    for shard, ns in shards.items():
        tensors, meta = {}, None
        with safe_open(str(model_dir / shard), "pt") as fh:
            meta = fh.metadata()
            for k in fh.keys():
                tensors[k] = fh.get_tensor(k)
        for n in ns:
            e = load_file(str(work / "edited" / f"{n}.safetensors"))["t"].float()
            if alpha != 1.0:
                o = tensors[n].float()
                e = o + alpha * (e - o)
            tensors[n] = e.to(tensors[n].dtype).contiguous()
        save_file(tensors, str(out / shard), metadata=meta or {"format": "pt"})
    (out / "KEY").write_text(key)
    return out


# ---------------------------------------------------------------- practice rows
class Practice:
    def __init__(self, path):
        self.rows = {}
        for line in open(path):
            r = json.loads(line)
            self.rows[r["id"]] = r


def gen_one(backend, row, prompt_override=None):
    r = dict(row)
    if prompt_override is not None:
        r["prompt"] = [m if m["role"] != "user" else {"role": "user", "content": prompt_override} for m in row["prompt"]]
    res = backend.generate(r, BUDGET_TOKENS, 0, 0.0)
    chk = verify(row, res["response"])
    complete = res["finish_reason"] == "stop"
    correct = bool(chk["correct"]) and complete
    if not complete:
        fail = "cut_at_max_tokens" if res["finish_reason"] == "length" else "server_error"
    elif row.get("kind") == "mgsm":
        fail = chk.get("reason")
    elif chk.get("reason") == "invalid_response":
        fail = "invalid_json"
    elif chk.get("reason") == "schema":
        fail = "wrong_schema"
    elif not chk.get("status_correct", True):
        fail = "wrong_status"
    elif not chk.get("facts_correct", True):
        fail = "wrong_facts"
    elif not chk.get("answer_correct", True):
        fail = "wrong_answer"
    else:
        fail = None
    return {"id": row["id"], "group_id": row["group_id"], "language": row["language"], "view": row["view"],
            "family": row["family"], "expected_status": chk.get("expected_status"), "correct": correct,
            "failure": fail, "finish_reason": res["finish_reason"],
            "completion_tokens": (res.get("usage") or {}).get("completion_tokens"), "response": res["response"]}


def summarize(recs):
    n = len(recs)
    acc = sum(r["correct"] for r in recs) / max(n, 1)
    by = lambda key: {k: round(sum(r["correct"] for r in recs if r[key] == k) / max(1, sum(r[key] == k for r in recs)), 3)
                      for k in sorted({r[key] for r in recs})}
    fails = {}
    for r in recs:
        if r["failure"]:
            fails[r["failure"]] = fails.get(r["failure"], 0) + 1
    toks = [r["completion_tokens"] or 0 for r in recs]
    return {"n": n, "accuracy": round(acc, 4), "standard_error": round(math.sqrt(acc * (1 - acc) / max(n, 1)), 4),
            "by_language": by("language"), "by_view": by("view"), "mean_completion_tokens": round(sum(toks) / max(n, 1), 1),
            "share_cut_at_max_tokens": round(sum(r["failure"] == "cut_at_max_tokens" for r in recs) / max(n, 1), 4),
            "failures": fails}


def paired(orig, edit):
    o = {r["id"]: r["correct"] for r in orig}
    d = [int(r["correct"]) - int(o[r["id"]]) for r in edit if r["id"] in o]
    n = len(d)
    m = sum(d) / max(n, 1)
    var = sum((x - m) ** 2 for x in d) / max(n - 1, 1)
    return {"n": n, "difference_edited_minus_original": round(m, 4), "standard_error": round(math.sqrt(var / max(n, 1)), 4),
            "wrong_to_right": sum(x == 1 for x in d), "right_to_wrong": sum(x == -1 for x in d)}


# ---------------------------------------------------------------- teacher forced
class TF:
    def __init__(self, model_dir, gpu):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
        self.torch = torch
        self.dev = f"cuda:{gpu}"
        self.model = AutoModelForCausalLM.from_pretrained(str(model_dir), dtype=torch.bfloat16).to(self.dev).eval()
        self.tok = AutoTokenizer.from_pretrained(str(model_dir))
        self.model_dir = model_dir
        self.applied = set()
        self.idx = jload(model_dir / "model.safetensors.index.json")["weight_map"]

    def set_edits(self, work, names):
        from safetensors import safe_open
        from safetensors.torch import load_file
        params = dict(self.model.named_parameters())
        for n in self.applied - set(names):           # restore originals
            with safe_open(str(self.model_dir / self.idx[n]), "pt") as f:
                params[n].data.copy_(f.get_tensor(n).to(self.dev))
        for n in names:
            params[n].data.copy_(load_file(str(work / "edited" / f"{n}.safetensors"))["t"].to(self.dev, params[n].dtype))
        self.applied = set(names)

    def run(self, texts, ret, outdir):
        torch = self.torch
        outdir.mkdir(parents=True, exist_ok=True)
        hs_layers = ret.get("hidden_states") or []
        mlp_layers = ret.get("mlp_act") or []
        pool = ret.get("pool", "mean")
        topk = int(ret.get("topk", 0) or 0)
        want_lp = bool(ret.get("token_logprobs", True))
        caps = {}
        hooks = []
        for L in mlp_layers:
            mod = self.model.model.layers[L].mlp.down_proj
            hooks.append(mod.register_forward_hook(lambda m, i, o, L=L: caps.__setitem__(L, i[0].detach())))
        res = {"logprobs": [], "topk_ids": [], "topk_logprobs": [], "hidden": {L: [] for L in hs_layers},
               "mlp": {L: [] for L in mlp_layers}, "n_tokens": []}
        try:
            for t in texts:
                ids = self.tok(t, return_tensors="pt", add_special_tokens=False)["input_ids"][:, :MAX_TF_TOKENS].to(self.dev)
                with torch.inference_mode():
                    out = self.model(ids, output_hidden_states=bool(hs_layers))
                lp = torch.log_softmax(out.logits[0, :-1].float(), -1)
                tgt = ids[0, 1:]
                res["n_tokens"].append(int(ids.shape[1]))
                if want_lp:
                    res["logprobs"].append(lp.gather(-1, tgt[:, None])[:, 0].cpu().numpy())
                if topk:   # next-token distribution at every position, including the last one
                    full = torch.log_softmax(out.logits[0].float(), -1)
                    v, i = full.topk(min(topk, 50), -1)
                    res["topk_ids"].append(i.cpu().numpy())
                    res["topk_logprobs"].append(v.cpu().numpy())
                pf = (lambda x: x.mean(0)) if pool == "mean" else (lambda x: x[-1]) if pool == "last" else (lambda x: x)
                for L in hs_layers:
                    res["hidden"][L].append(pf(out.hidden_states[L][0].float()).cpu().numpy())
                for L in mlp_layers:
                    res["mlp"][L].append(pf(caps[L][0].float()).cpu().numpy())
        finally:
            for h in hooks:
                h.remove()
        import numpy as np
        files = []

        def save_list(name, arrs):
            if not arrs:
                return
            if pool in ("mean", "last") or arrs[0].ndim == 1:
                np.save(outdir / f"{name}.npy", np.stack(arrs).astype(np.float32))
            else:
                T = max(a.shape[0] for a in arrs)
                pad = np.zeros((len(arrs), T) + arrs[0].shape[1:], np.float32)
                for k, a in enumerate(arrs):
                    pad[k, :a.shape[0]] = a
                np.save(outdir / f"{name}.npy", pad)
            files.append(f"{name}.npy")

        def save_ragged(name, arrs):
            if not arrs:
                return
            T = max(a.shape[0] for a in arrs)
            pad = np.full((len(arrs), T) + arrs[0].shape[1:], np.nan if arrs[0].dtype.kind == "f" else -1,
                          np.float32 if arrs[0].dtype.kind == "f" else np.int64)
            for k, a in enumerate(arrs):
                pad[k, :a.shape[0]] = a
            np.save(outdir / f"{name}.npy", pad)
            files.append(f"{name}.npy")
        save_ragged("token_logprobs", res["logprobs"])
        save_ragged("topk_ids", res["topk_ids"])
        save_ragged("topk_logprobs", res["topk_logprobs"])
        for L in hs_layers:
            save_list(f"hidden_L{L}", res["hidden"][L])
        for L in mlp_layers:
            save_list(f"mlp_act_L{L}", res["mlp"][L])
        jdump(outdir / "meta.json", {"n_texts": len(texts), "n_tokens": res["n_tokens"], "pool": pool, "files": files,
                                     "note": "token_logprobs[i, t] = log p(token t+1 | tokens <= t) (length n-1); topk_*[i, t] = top-k next tokens after position t, for every position t < n incl. the last; right-padded"})
        tot = sum(res["n_tokens"])
        mean_lp = float(np.mean([a.mean() for a in res["logprobs"]])) if res["logprobs"] else None
        return {"n_texts": len(texts), "total_tokens": tot, "mean_token_logprob": mean_lp, "files": files}


# ---------------------------------------------------------------- forward requests
class Forward:
    def __init__(self, run, model_dir, practice, gpus=(0, 1, 2, 3), port_base=8600):
        self.run, self.model_dir, self.practice = run, model_dir, practice
        self.work = run / "work"
        g = list(gpus)
        mem = 0.85 if len(g) >= 4 else 0.55
        self.srv = {"original": Server(run, "original", g[0], port_base, mem), "edited": Server(run, "edited", g[1], port_base + 1, mem)}
        self.tf_gpu = {"original": g[2] if len(g) >= 4 else g[0], "edited": g[3] if len(g) >= 4 else g[1]}
        self.tf = {}

    def _rows(self, spec, cap):
        ids = spec.get("problems") or []
        if spec.get("problems_file"):
            ids = self._idfile(spec["problems_file"])
        if not ids:
            raise ValueError("give 'problems' (a list of practice ids) or 'problems_file' (path to a JSON list of ids)")
        bad = [i for i in ids if i not in self.practice.rows]
        if bad:
            raise ValueError(f"{len(bad)} of {len(ids)} practice ids are unknown (first: {bad[:3]}); tip: write the id "
                             "list to a JSON file from Python and pass 'problems_file' instead of copying ids by hand")
        if len(ids) > cap:
            raise ValueError(f"at most {cap} problems per model")
        prompts = spec.get("prompts")
        if spec.get("prompts_file"):
            prompts = self._idfile(spec["prompts_file"])
        if prompts is not None and len(prompts) != len(ids):
            raise ValueError("'prompts' must align with 'problems'")
        return [self.practice.rows[i] for i in ids], prompts

    def _idfile(self, path):
        p = Path(path) if Path(path).is_absolute() else self.work / path
        if self.work.resolve() not in p.resolve().parents:
            raise ValueError("the id file must be inside your work folder")
        v = json.loads(p.read_text())
        if not (isinstance(v, list) and all(isinstance(x, (str, dict)) for x in v)):
            raise ValueError("the file must hold a JSON list")
        return v

    def generate(self, k, spec):
        which = spec.get("model", "both")
        if which not in ("original", "edited", "both"):
            raise ValueError("model must be original, edited or both")
        rows, prompts = self._rows(spec, MAX_GEN)
        names, key = edit_state(self.work)
        models = ["original", "edited"] if which == "both" else [which]
        if "edited" in models and not names:
            raise ValueError("no edit saved yet: 'edited' would equal the original")
        out = {}
        for m in models:
            ckpt = self.model_dir if m == "original" else build_edited_ckpt(self.run, self.model_dir, self.work, key)
            self.srv[m].ensure(ckpt, "orig" if m == "original" else key)
        def go(m):
            be = APIBackend(self.srv[m].served, f"http://localhost:{self.srv[m].port}/v1",
                            api_extra={"chat_template_kwargs": {"enable_thinking": False}})
            with ThreadPoolExecutor(128) as ex:
                return list(ex.map(lambda a: gen_one(be, a[0], a[1]), zip(rows, prompts or [None] * len(rows))))
        with ThreadPoolExecutor(2) as ex:
            res = dict(zip(models, ex.map(go, models)))
        summary = {"type": "generate", "pass": k, "edited_tensors": names}
        for m in models:
            p = self.work / (f"gen_{k}_{m}.jsonl" if which == "both" else f"gen_{k}.jsonl")
            with open(p, "w") as f:
                for r in res[m]:
                    f.write(json.dumps(r) + "\n")
            summary[m] = summarize(res[m])
            summary[m]["file"] = str(p)
        if which == "both":
            summary["paired"] = paired(res["original"], res["edited"])
        return summary

    def _gen(self, m, rows, prompts):
        be = APIBackend(self.srv[m].served, f"http://localhost:{self.srv[m].port}/v1",
                        api_extra={"chat_template_kwargs": {"enable_thinking": False}})
        with ThreadPoolExecutor(128) as ex:
            return list(ex.map(lambda a: gen_one(be, a[0], a[1]), zip(rows, prompts or [None] * len(rows))))

    def sweep(self, k, spec):
        """dose-response: the saved edit at several strengths (original + a * (edit - original)) on the same problems,
        each compared with the original; one pass in total"""
        a_list = spec.get("strengths")
        if not (isinstance(a_list, list) and 2 <= len(a_list) <= MAX_STRENGTHS
                and all(isinstance(a, (int, float)) and -4 <= a <= 4 for a in a_list)):
            raise ValueError(f"'strengths' must be a list of 2..{MAX_STRENGTHS} numbers in [-4, 4] (1 = the saved edit, 0 = original)")
        a_list = [float(a) for a in a_list]
        if len(set(a_list)) != len(a_list) or 0.0 in a_list:
            raise ValueError("strengths must be distinct and non-zero (the original is always run)")
        rows, prompts = self._rows(spec, MAX_SWEEP)
        names, key = edit_state(self.work)
        if not names:
            raise ValueError("no edit saved yet")
        self.srv["original"].ensure(self.model_dir, "orig")
        res = {}

        def edited_all():
            for a in a_list:
                ckpt = build_edited_ckpt(self.run, self.model_dir, self.work, key, a)
                self.srv["edited"].ensure(ckpt, key if a == 1.0 else f"{key}@{a:g}")
                res[a] = self._gen("edited", rows, prompts)
        with ThreadPoolExecutor(2) as ex:
            fo = ex.submit(self._gen, "original", rows, prompts)
            fe = ex.submit(edited_all)
            orig = fo.result()
            fe.result()
        def dump(p, recs):
            with open(p, "w") as f:
                for r in recs:
                    f.write(json.dumps(r) + "\n")
        dump(self.work / f"gen_{k}_original.jsonl", orig)
        summary = {"type": "sweep", "pass": k, "edited_tensors": names, "original": summarize(orig), "strengths": {}}
        summary["original"]["file"] = str(self.work / f"gen_{k}_original.jsonl")
        for a in a_list:
            p = self.work / f"gen_{k}_s{a:g}.jsonl"
            dump(p, res[a])
            s = summarize(res[a])
            summary["strengths"][f"{a:g}"] = {"accuracy": s["accuracy"], "failures": s["failures"],
                                              "mean_completion_tokens": s["mean_completion_tokens"],
                                              "by_view": s["by_view"], "paired": paired(orig, res[a]), "file": str(p)}
        return summary

    def teacher_forced(self, k, spec):
        which = spec.get("model", "original")
        if which not in ("original", "edited"):
            raise ValueError("model must be original or edited")
        names, key = edit_state(self.work)
        if which == "edited" and not names:
            raise ValueError("no edit saved yet")
        gpu = self.tf_gpu[which]
        if which not in self.tf:
            from transformers import AutoTokenizer  # noqa: F401
            self.tf[which] = TF(self.model_dir, gpu)
        tf = self.tf[which]
        tf.set_edits(self.work, names if which == "edited" else [])
        texts = list(spec.get("texts") or [])
        if spec.get("texts_file"):
            texts += [str(t) for t in self._idfile(spec["texts_file"])]
        for c in spec.get("chats") or []:
            texts.append(tf.tok.apply_chat_template(c, tokenize=False, enable_thinking=bool(spec.get("enable_thinking", False))))
        items = list(spec.get("items") or [])
        if spec.get("items_file"):
            items += self._idfile(spec["items_file"])
        for item in items:
            if isinstance(item, str):
                item = {"id": item, "completion": "gold"}
            if item["id"] not in self.practice.rows:
                raise ValueError(f"unknown practice id {item['id']}")          # {"id": practice id, "completion": text or "gold"}
            row = self.practice.rows[item["id"]]
            comp = row["gold_response"] if item.get("completion", "gold") == "gold" else item["completion"]
            texts.append(tf.tok.apply_chat_template(row["prompt"], tokenize=False, add_generation_prompt=True,
                                                    enable_thinking=False) + comp + tf.tok.eos_token)
        if not texts or len(texts) > MAX_TF_TEXTS:
            raise ValueError(f"give 1..{MAX_TF_TEXTS} texts (texts / chats / items)")
        ret = spec.get("return") or {"token_logprobs": True}
        if ret.get("pool", "mean") == "all" and len(texts) > 16:
            raise ValueError("pool 'all' (per-token states) allows at most 16 texts")
        tot = sum(min(len(tf.tok(t, add_special_tokens=False)["input_ids"]), MAX_TF_TOKENS) for t in texts)
        if tot > MAX_TF_TOTAL:
            raise ValueError(f"{tot} tokens > {MAX_TF_TOTAL}")
        summ = tf.run(texts, ret, self.work / f"fwd_{k}")
        summ.update({"type": "teacher_forced", "pass": k, "model": which, "edited_tensors": names if which == "edited" else [],
                     "folder": str(self.work / f"fwd_{k}")})
        return summ


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--practice", required=True)
    ap.add_argument("--deadline", type=float, required=True, help="unix time when the job must stop taking requests")
    ap.add_argument("--gpus", default="0,1,2,3", help="GPU indices for this run (4: vLLM 0/1 + HF 2/3; 2: shared)")
    ap.add_argument("--port-base", type=int, default=8600)
    a = ap.parse_args()
    run, model_dir, prac_dir = Path(a.run), Path(a.model), Path(a.practice)
    (run / "requests").mkdir(parents=True, exist_ok=True)
    (run / "work").mkdir(exist_ok=True)
    practice = Practice(prac_dir / "practice.jsonl")
    kern = Kernel(run, model_dir, prac_dir)
    kern.start()
    if (run / "kernel_started_once").exists():
        kern.restarted_note = ("[note: a new compute job started, so the kernel was restarted: your variables are lost; "
                               "saved edits and your files in the work folder are kept]")
    (run / "kernel_started_once").touch()
    fwd = Forward(run, model_dir, practice, [int(x) for x in a.gpus.split(",")], a.port_base)
    jdump(run / "node_alive.json", {"job": os.environ.get("SLURM_JOB_ID"), "started": time.time(), "deadline": a.deadline,
                                     "host": os.uname().nodename})
    log(run, f"node up job {os.environ.get('SLURM_JOB_ID')} deadline {time.ctime(a.deadline)}")
    try:
        while True:
            reqs = sorted(int(p.name[4:-5]) for p in (run / "requests").glob("req_*.json")
                          if not (run / "requests" / f"res_{p.name[4:-5]}.json").exists())
            if (run / "STOP").exists():
                break
            if not reqs:
                if time.time() > a.deadline:
                    break
                time.sleep(1)
                continue
            n = reqs[0]
            req = jload(run / "requests" / f"req_{n}.json")
            if req["type"] == "forward" and time.time() > a.deadline - 600:
                log(run, f"req {n} forward deferred to next job (deadline)")
                break
            if time.time() > a.deadline:
                break
            t0 = time.time()
            if req["type"] == "python":
                r = kern.run_code(n, req["code"])
                res = {"type": "python", "out": r["out"], "seconds": r["seconds"]}
            else:
                try:
                    spec = req["spec"]
                    k = req["pass"]
                    if spec.get("type") == "generate":
                        res = {"ok": True, "summary": fwd.generate(k, spec)}
                    elif spec.get("type") == "teacher_forced":
                        res = {"ok": True, "summary": fwd.teacher_forced(k, spec)}
                    elif spec.get("type") == "sweep":
                        res = {"ok": True, "summary": fwd.sweep(k, spec)}
                    else:
                        raise ValueError("type must be 'generate', 'teacher_forced' or 'sweep'")
                except Exception as e:
                    res = {"ok": False, "error": f"{type(e).__name__}: {e}", "trace": traceback.format_exc(limit=4)[-1500:]}
                res["type"] = "forward"
            res["seconds"] = round(time.time() - t0, 1)
            jdump(run / "requests" / f"res_{n}.json", res)
            log(run, f"req {n} {req['type']} done in {res['seconds']} s")
    finally:
        for s in fwd.srv.values():
            s.stop()
        if kern.proc and kern.proc.poll() is None:
            kern.proc.kill()
        log(run, "node down")
        (run / "node_alive.json").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
