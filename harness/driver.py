"""WSP driver (login node): one call = one programmer turn.
programmer: session  (a Claude session writes each reply to RUN/inbox/tNNN.md; no API cost)
          | openai:<base_url>|<model>  (a model served on MN5, e.g. GLM-5.3 / Muse-Spark-Open)
          | scripted:<file with a JSON list of replies>  (harness tests)
          | opencode:<model-id>  (OpenCode Go flat subscription, hosted models)
          | anthropic:<model>  (paid API; NOT used in this project)"""
import argparse, json, os, re, sys, time, urllib.request, urllib.error
from pathlib import Path

S = "${WSP_ROOT}"
KEYFILE = f"{S}/.anthropic_key"
MAX_PY = 300
HANDOFF_TURNS = 40
BLOCK = re.compile(r"```(python|py|forward|json)?[ \t]*\n(.*?)```", re.S)


def classify(tag, body):
    """python/py -> python; forward -> forward; untagged or json -> forward if it is a forward-request JSON object,
    else python (untagged) / invalid (json)"""
    if tag in ("python", "py"):
        return "python"
    if tag == "forward":
        return "forward"
    try:
        v = json.loads(body)
        if isinstance(v, dict) and v.get("type") in ("generate", "teacher_forced", "sweep"):
            return "forward"
    except ValueError:
        pass
    return "python" if tag == "" else "forward"


def jload(p, default=None):
    p = Path(p)
    return json.loads(p.read_text()) if p.exists() else default


def jdump(p, obj):
    tmp = str(p) + ".tmp"
    Path(tmp).write_text(json.dumps(obj, indent=1))
    os.replace(tmp, p)


# ------------------------------------------------------------------ programmers
def call_anthropic(model, system, messages, cfg):
    key = Path(KEYFILE).read_text().strip()
    body = {"model": model, "max_tokens": cfg.get("max_tokens", 32000), "system": system, "messages": messages}
    if cfg.get("thinking_budget"):
        body["thinking"] = {"type": "enabled", "budget_tokens": cfg["thinking_budget"]}
    data = json.dumps(body).encode()
    for attempt in range(8):
        req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=data, headers={
            "content-type": "application/json", "x-api-key": key, "anthropic-version": "2023-06-01"})
        try:
            with urllib.request.urlopen(req, timeout=900) as r:
                out = json.load(r)
            text = "".join(b.get("text", "") for b in out["content"] if b["type"] == "text")
            return text, out["content"], out.get("usage", {}), out.get("stop_reason")
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:500]
            if e.code in (429, 500, 502, 503, 504, 529) and attempt < 7:
                time.sleep(min(30 * 2 ** attempt, 600))
                continue
            raise RuntimeError(f"Anthropic API HTTP {e.code}: {msg}")
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt < 7:
                time.sleep(60)
                continue
            raise RuntimeError(f"Anthropic API unreachable: {e}")


def call_openai(base_url, model, system, messages, cfg):
    msgs = [{"role": "system", "content": system}] + [
        {"role": m["role"], "content": m["content"] if isinstance(m["content"], str) else
         "".join(b.get("text", "") for b in m["content"] if b.get("type") == "text")} for m in messages]
    body = {"model": model, "messages": msgs, "max_tokens": cfg.get("max_tokens", 32000)}
    body.update(cfg.get("openai_extra", {}))
    req = urllib.request.Request(base_url.rstrip("/") + "/chat/completions", data=json.dumps(body).encode(),
                                 headers={"content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=3600) as r:
        out = json.load(r)
    msg = out["choices"][0]["message"]
    text = msg.get("content") or ""
    return text, text, out.get("usage", {}), out["choices"][0].get("finish_reason")


class AwaitReply(Exception):
    pass


OC_KEYFILE = f"{S}/API_KEY_FILE"
OC_URL = "https://opencode.ai/inference/go/openai/v1/chat/completions"


def call_opencode(model, system, messages, cfg, run):
    """OpenCode Go (flat subscription), OpenAI-compatible chat completions; key read from a file, never logged"""
    key = Path(cfg.get("opencode_keyfile") or OC_KEYFILE).read_text().strip()   # second subscription key: API_KEY_FILE_2
    msgs = [{"role": "system", "content": system}] + [
        {"role": m["role"], "content": m["content"] if isinstance(m["content"], str) else
         "".join(b.get("text", "") for b in m["content"] if b.get("type") == "text")} for m in messages]
    body = {"model": model, "messages": msgs, "max_tokens": cfg.get("max_tokens", 32000)}
    body.update(cfg.get("openai_extra", {}))
    data = json.dumps(body).encode()
    for attempt in range(12):
        req = urllib.request.Request(OC_URL, data=data, headers={
            "content-type": "application/json", "authorization": "Bearer " + key,
            "user-agent": "probeforge-wsp-harness/0.2", "x-opencode-session": f"wsp-{run.name}"})
        try:
            with urllib.request.urlopen(req, timeout=3600) as r:
                out = json.load(r)
            msg = out["choices"][0]["message"]
            text = msg.get("content") or ""
            usage = out.get("usage", {})
            usage["reasoning_chars"] = len(msg.get("reasoning_content") or "")
            return text, text, usage, out["choices"][0].get("finish_reason")
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            if e.code in (429, 500, 502, 503, 504, 529) and attempt < 11:
                time.sleep(min(60 * 2 ** attempt, 300))
                continue
            raise RuntimeError(f"OpenCode HTTP {e.code}: {msg}")
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt < 7:
                time.sleep(60)
                continue
            raise RuntimeError(f"OpenCode unreachable: {e}")


TK_KEYFILE = f"{S}/API_KEY_FILE_3"
TK_URL = "https://tinker.thinkingmachines.dev/services/tinker-prod/oai/api/v1/chat/completions"


def call_tinker(model, system, messages, cfg, run):
    """Thinking Machines Tinker OpenAI-compatible endpoint (e.g. thinkingmachines/Inkling-2-Small); key read from a file,
    never logged; cumulative token use per run recorded in tinker_usage.json and capped by cfg["token_cap"]"""
    key = Path(TK_KEYFILE).read_text().strip()
    up = run / "tinker_usage.json"
    used = jload(up, {"prompt_tokens": 0, "completion_tokens": 0, "calls": 0})
    if used["prompt_tokens"] + used["completion_tokens"] > cfg.get("token_cap", 30_000_000):
        raise RuntimeError(f"Tinker token cap reached ({used})")
    msgs = [{"role": "system", "content": system}] + [
        {"role": m["role"], "content": m["content"] if isinstance(m["content"], str) else
         "".join(b.get("text", "") for b in m["content"] if b.get("type") == "text")} for m in messages]
    body = {"model": model, "messages": msgs, "max_tokens": cfg.get("max_tokens", 32000), "separate_reasoning": True}
    body.update(cfg.get("openai_extra", {}))
    data = json.dumps(body).encode()
    for attempt in range(12):
        req = urllib.request.Request(TK_URL, data=data, headers={
            "content-type": "application/json", "authorization": "Bearer " + key, "user-agent": "probeforge-wsp-harness/0.2"})
        try:
            with urllib.request.urlopen(req, timeout=3600) as r:
                out = json.load(r)
            msg = out["choices"][0]["message"]
            text = msg.get("content") or ""
            usage = out.get("usage", {}) or {}
            usage["reasoning_chars"] = len(msg.get("reasoning_content") or "")
            if not text.strip():
                # format compatibility: some models answer with a tool call (no tools are offered) or leave the code
                # block inside the reasoning channel; recover the code and record which path was used
                parts = []
                for tc in msg.get("tool_calls") or []:
                    arg = (tc.get("function") or {}).get("arguments") or ""
                    try:
                        a = json.loads(arg) if isinstance(arg, str) else arg
                    except Exception:
                        a = {"code": arg}
                    if isinstance(a, dict):
                        a = a.get("args", a) if isinstance(a.get("args"), dict) else a
                        code = next((a[k] for k in ("code", "snippet", "source", "python", "input", "script") if isinstance(a.get(k), str)), None)
                        kind = "forward" if (a.get("type") == "forward" or "problems" in a or "texts" in a or "items" in a) else "python"
                        if code is None and kind == "forward":
                            code = json.dumps({k: v for k, v in a.items()})
                        if code:
                            parts.append(f"```{kind}\n{code}\n```")
                if parts:
                    text, usage["recovered"] = "\n".join(parts), "tool_call"
                else:
                    blocks = re.findall(r"```(?:python|py|forward)\s*\n.*?```", msg.get("reasoning_content") or "", re.S)
                    if blocks:
                        text, usage["recovered"] = blocks[-1], "reasoning_block"
                if not usage.get("recovered"):
                    usage["reasoning_tail"] = (msg.get("reasoning_content") or "")[-500:]
                with open(run / "empty_replies.jsonl", "a") as f:
                    f.write(json.dumps({"time": time.time(), "recovered": usage.get("recovered"), "tool_calls": msg.get("tool_calls"),
                                        "reasoning_tail": (msg.get("reasoning_content") or "")[-600:],
                                        "finish": out["choices"][0].get("finish_reason")}) + "\n")
            used["prompt_tokens"] += int(usage.get("prompt_tokens") or 0)
            used["completion_tokens"] += int(usage.get("completion_tokens") or 0)
            used["calls"] += 1
            jdump(up, used)
            return text, text, usage, out["choices"][0].get("finish_reason")
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            if e.code in (429, 500, 502, 503, 504, 529) and attempt < 11:
                time.sleep(min(60 * 2 ** attempt, 300))
                continue
            raise RuntimeError(f"Tinker HTTP {e.code}: {msg}")
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt < 7:
                time.sleep(60)
                continue
            raise RuntimeError(f"Tinker unreachable: {e}")


def call(cfg, system, messages, turn, run=None):
    p = cfg["programmer"]
    if p.startswith("tinker:"):
        return call_tinker(p.split(":", 1)[1], system, messages, cfg, run)
    if p.startswith("opencode:"):
        return call_opencode(p.split(":", 1)[1], system, messages, cfg, run)
    if p == "session":
        f = run / "inbox" / f"t{turn:03d}.md"
        if not f.exists() or f.stat().st_size == 0 or time.time() - f.stat().st_mtime < 3:   # still being written
            (run / "outbox").mkdir(exist_ok=True)
            (run / "outbox" / f"t{turn:03d}.txt").write_text(messages[-1]["content"] if isinstance(messages[-1]["content"], str)
                                                              else messages[-1]["content"][-1]["text"])
            raise AwaitReply()
        text = f.read_text()
        return text, text, {}, "session"
    if p.startswith("anthropic:"):
        return call_anthropic(p.split(":", 1)[1], system, messages, cfg)
    if p.startswith("openai:"):
        base, model = p.split(":", 1)[1].split("|", 1)
        return call_openai(base, model, system, messages, cfg)
    if p.startswith("scripted:"):
        replies = json.loads(Path(p.split(":", 1)[1]).read_text())
        text = replies[min(turn - 1, len(replies) - 1)]
        return text, text, {}, "scripted"
    raise ValueError(p)


# ------------------------------------------------------------------ messages
def with_cache(messages):
    """keep a single cache breakpoint on the last user message"""
    out = []
    for m in messages:
        c = m["content"]
        if isinstance(c, list):
            c = [{k: v for k, v in b.items() if k != "cache_control"} for b in c]
        out.append({"role": m["role"], "content": c})
    if out and out[-1]["role"] == "user":
        c = out[-1]["content"]
        if isinstance(c, str):
            c = [{"type": "text", "text": c}]
        c[-1] = dict(c[-1], cache_control={"type": "ephemeral"})
        out[-1]["content"] = c
    return out


def status_line(st):
    return (f"[forward passes used: {st['passes_used']} of {st['budget']}; Python runs used: {st['py_runs']} of {MAX_PY}]")


def format_result(st, req, res):
    if res["type"] == "python":
        return f"Output of your code (Python run {req['py_run']} of {MAX_PY}, {res['seconds']} s):\n{res['out']}"
    if res.get("ok"):
        return (f"Forward pass {req['pass']} of {st['budget']} finished ({res['seconds']} s). Summary:\n"
                + json.dumps(res["summary"], indent=1))
    return f"The forward request failed and was NOT counted against your budget:\n{res.get('error')}"


def handoff_text(run, st, task):
    notes = (run / "work" / "notes.md")
    nt = notes.read_text()[-30000:] if notes.exists() else "(no /work/notes.md)"
    eds = sorted(f.name[:-12] for f in (run / "work" / "edited").glob("*.safetensors")) if (run / "work" / "edited").exists() else []
    return (task + "\n\n=== HANDOFF ===\nThis is a continuation of your earlier session, restarted in a new conversation "
            "to keep the context short. The Python kernel keeps running (unless told otherwise) and /work is unchanged.\n"
            f"{status_line(st)}\nCurrently edited tensors: {eds or 'none'}\nYour notebook notes.md in the work folder (last part):\n{nt}\n=== END HANDOFF ===")


# ------------------------------------------------------------------ one step
def step(run):
    cfg = jload(run / "config.json")
    st = jload(run / "state.json")
    task = (run / "task.txt").read_text()
    if st["done"]:
        print("DONE")
        return
    reqd = run / "requests"
    user_parts = []
    if st.get("pending"):
        n = st["pending"]
        res = jload(reqd / f"res_{n}.json")
        if res is None:
            print("WAIT")
            return
        req = jload(reqd / f"req_{n}.json")
        if req.get("harness") == "transfer_check":
            st["tc_done"] = True
            if res.get("ok"):
                user_parts.append("AUTOMATIC TRANSFER CHECK (run by the harness, not counted against your budget): your current edit "
                                  "vs the original on 512 transfer_check problems from families you were not tuning on "
                                  f"({res['seconds']} s). Summary:\n" + json.dumps(res["summary"], indent=1) +
                                  "\nNow make your final choice: keep the edit, change it with Python (no forward passes remain for "
                                  "checking a change), or drop it (an empty edit submits the original model). Then reply WITHOUT a "
                                  "code block, saying what you submit and why, taking this transfer check into account.")
            else:
                user_parts.append("The automatic transfer check failed (" + str(res.get("error"))[:300] + "). Make your final choice "
                                  "now and reply WITHOUT a code block.")
        else:
            if res["type"] == "forward" and res.get("ok"):
                st["passes_used"] += 1
            user_parts.append(format_result(st, req, res))
        st["pending"] = None
    if st.get("feedback"):
        user_parts.append(st.pop("feedback"))
    for f in sorted((run / "notices").glob("*.txt")) if (run / "notices").exists() else []:
        if f.name not in st["notices_sent"]:
            user_parts.append("Note from the experimenters:\n" + f.read_text().strip())
            st["notices_sent"].append(f.name)
    if cfg.get("token_soft_cap") and not st["final_requested"]:
        u = jload(run / "tinker_usage.json", {})
        if u.get("prompt_tokens", 0) + u.get("completion_tokens", 0) >= cfg["token_soft_cap"]:
            user_parts.append("The session has reached its compute budget. Make your final choice now: the tensors in your edit "
                              "folder when you finish are submitted. Reply WITHOUT a code block, saying what you changed, the evidence "
                              "for it (measured paired gain with its standard error) and why you expect it to help.")
            st["final_requested"] = True
    if st["turn"] >= cfg.get("max_turns", 300) and not st["final_requested"]:
        user_parts.append(f"The session has reached its limit of {cfg.get('max_turns', 300)} turns. Make your final choice now: "
                          "the tensors in your edit folder when you finish are submitted. Reply WITHOUT a code block, saying what "
                          "you changed, the evidence for it (measured paired gain with its standard error) and why you expect it to help.")
        st["final_requested"] = True
    if st["passes_used"] >= st["budget"] and not st["final_requested"]:
        user_parts.append("You have used all forward passes. Make your final choice now: the tensors in /work/edited "
                          "when you finish are submitted. Reply WITHOUT a code block, saying what you changed, the "
                          "evidence for it (measured paired gain with its standard error) and why you expect it to help. "
                          "(You may still run Python to finalize the edit before that reply.)")
        st["final_requested"] = True
    conv = run / f"conv_{st['conv']}.json"
    messages = jload(conv, [])
    if st["turn"] == 0:
        text = task
    elif st["conv_turns"] >= cfg.get("handoff_turns", HANDOFF_TURNS) or \
            sum(len(json.dumps(m["content"])) for m in messages) > cfg.get("max_context_chars", 10 ** 9):
        st["conv"] += 1
        st["conv_turns"] = 0
        conv = run / f"conv_{st['conv']}.json"
        messages = []
        text = handoff_text(run, st, task) + "\n\n" + "\n\n".join(user_parts)
    else:
        text = "\n\n".join(user_parts)
    text = text + "\n\n" + status_line(st)
    st["turn"] += 1
    st["conv_turns"] += 1
    tdir = run / "turns" / f"t{st['turn']:03d}"
    tdir.mkdir(parents=True, exist_ok=True)
    (tdir / "prompt.txt").write_text(text)
    messages.append({"role": "user", "content": text})
    t0 = time.time()
    try:
        reply, raw, usage, stop = call(cfg, cfg.get("system", "Answer the user's request."), with_cache(messages), st["turn"], run)
    except AwaitReply:
        print("AWAIT")          # state not saved: the same turn is rebuilt when the reply arrives
        return
    (tdir / "answer.md").write_text(reply)
    jdump(tdir / "run.json", {"programmer": cfg["programmer"], "usage": usage, "stop_reason": stop,
                              "seconds": round(time.time() - t0, 1), "conv": st["conv"], "time": time.ctime()})
    empty_visible = not (raw.strip() if isinstance(raw, str) else raw)
    if empty_visible:
        # some upstreams reject empty assistant messages in the history; for reasoning models whose reply had only hidden
        # reasoning, keep the end of that reasoning so the next turn is not a blank (harness v6 compatibility fix)
        tail = (usage or {}).get("reasoning_tail") if isinstance(usage, dict) else None
        raw = ("(no visible reply; end of my hidden reasoning: " + " ".join(tail.split()) + ")") if tail else "(empty reply)"
    messages.append({"role": "assistant", "content": raw})
    jdump(conv, messages)
    blocks = BLOCK.findall(reply)
    if len(blocks) == 0:
        eds = list((run / "work" / "edited").glob("*.safetensors")) if (run / "work" / "edited").exists() else []
        if st["final_requested"] and cfg.get("transfer_check_ids") and eds and not st.get("tc_done"):
            # mandatory transfer check before the final answer (harness v5)
            (run / "final_answer_draft.md").write_text(reply)
            ids = json.loads(Path(cfg["transfer_check_ids"]).read_text())
            (run / "work" / "transfer_check_512.json").write_text(json.dumps(ids))
            n = st["next_req"]
            jdump(reqd / f"req_{n}.json", {"type": "forward", "harness": "transfer_check", "pass": "transfer-check",
                                           "spec": {"type": "generate", "model": "both", "problems_file": "transfer_check_512.json"},
                                           "turn": st["turn"]})
            st["pending"], st["next_req"] = n, n + 1
            print("REQ")
        elif st["final_requested"]:
            (run / "final_answer.md").write_text(reply)
            st["done"] = True
            print("FINAL")
        else:
            st["feedback"] = ("No code block found. Reply with exactly one block that starts with ```python or "
                              "```forward. (The session ends only after all forward passes are used.)")
            if empty_visible:
                st["feedback"] = ("Your last reply had no visible text: only the visible reply reaches the harness, your hidden "
                                  "reasoning is not run or shown. Write the code block itself in your visible reply: exactly one "
                                  "block that starts with ```python or ```forward.")
            print("NOBLOCK")
    elif len(blocks) > 1:
        st["feedback"] = "Your reply contained several code blocks; nothing was run. Send exactly one block per reply."
        print("MULTIBLOCK")
    else:
        tag, body = blocks[0]
        kind = classify(tag, body)
        n = st["next_req"]
        if kind == "python":
            if st["py_runs"] >= MAX_PY:
                st["feedback"] = f"You have used all {MAX_PY} Python runs; nothing was run."
            else:
                st["py_runs"] += 1
                jdump(reqd / f"req_{n}.json", {"type": "python", "code": body, "py_run": st["py_runs"], "turn": st["turn"]})
                st["pending"], st["next_req"] = n, n + 1
        else:
            try:
                spec = json.loads(body)
                if not isinstance(spec, dict):
                    raise ValueError("expected a JSON object")
            except ValueError as e:
                st["feedback"] = f"The forward block is not valid JSON ({e}); nothing was run or counted."
                spec = None
            if spec is not None:
                if st["passes_used"] >= st["budget"]:
                    st["feedback"] = "No forward passes are left; nothing was run. Make your final choice."
                else:
                    jdump(reqd / f"req_{n}.json", {"type": "forward", "spec": spec, "pass": st["passes_used"] + 1,
                                                   "turn": st["turn"]})
                    st["pending"], st["next_req"] = n, n + 1
        print("REQ" if st.get("pending") else "FEEDBACK")
    jdump(run / "state.json", st)


def init(run, cfg_path, task_path, budget):
    run.mkdir(parents=True, exist_ok=True)
    for d in ("requests", "turns", "work", "notices", "inbox", "outbox"):
        (run / d).mkdir(exist_ok=True)
    cfg = jload(cfg_path)
    jdump(run / "config.json", cfg)
    t = Path(task_path).read_text().replace("{BUDGET}", str(budget))
    paths = {"/model": cfg["model_dir"], "/practice": cfg["practice_dir"], "/work": str(run / "work"),
             "/zoo": cfg.get("zoo_dir", "/zoo")}
    t = re.sub(r"(?<![\w/])/(model|practice|work|zoo)\b", lambda m: paths["/" + m.group(1)], t)
    t = t.replace("{MAX_TENSORS}", str(cfg.get("max_edit_tensors", "")))
    (run / "task.txt").write_text(t)
    jdump(run / "state.json", {"turn": 0, "conv": 1, "conv_turns": 0, "passes_used": 0, "py_runs": 0, "budget": budget,
                               "pending": None, "next_req": 1, "done": False, "final_requested": False,
                               "notices_sent": []})
    print("initialized", run)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["init", "step"])
    ap.add_argument("--run", required=True)
    ap.add_argument("--config")
    ap.add_argument("--task")
    ap.add_argument("--budget", type=int)
    a = ap.parse_args()
    if a.cmd == "init":
        init(Path(a.run), a.config, a.task, a.budget)
    else:
        try:
            step(Path(a.run))
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {str(e)[:300]}")
            sys.exit(2)
