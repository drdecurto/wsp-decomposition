"""WSP weight kernel: a persistent Python 'notebook' over the target model's weights.
Runs on a compute node without network. Paths come from the environment: WSP_MODEL, WSP_PRACTICE, WSP_WORK.
Protocol: the node dispatcher writes /work/.kq/code_<n>.py; this process executes it in a persistent namespace and
writes /work/.kq/out_<n>.json. No GPU, gradients disabled, the model cannot be imported/run here (rules of the task)."""
import ast, contextlib, io, json, os, signal, sys, time, traceback

WORK = os.environ["WSP_WORK"]
Q = WORK + "/.kq"
TIMEOUT = int(os.environ.get("WSP_KERNEL_TIMEOUT", "900"))
MAX_OUT = int(os.environ.get("WSP_MAX_OUT", "10000"))

PRELUDE = r'''
import json, os, sys, math, numpy as np, torch
MODEL, PRACTICE, WORK = os.environ['WSP_MODEL'], os.environ['WSP_PRACTICE'], os.environ['WSP_WORK']
torch.set_grad_enabled(False)
for _m in ("transformers", "vllm", "accelerate", "peft"):
    sys.modules[_m] = None          # running the network in the kernel is not allowed
from safetensors import safe_open
from safetensors.torch import save_file as _save_file, load_file as _load_file
from tokenizers import Tokenizer
np.set_printoptions(precision=4, suppress=True, linewidth=160)
_IDX = json.load(open(MODEL + "/model.safetensors.index.json"))["weight_map"]
NAMES = sorted(_IDX)
CONFIG = json.load(open(MODEL + "/config.json"))
_FORBID = {"model.embed_tokens.weight", "lm_head.weight", "model.norm.weight"}
_ED = WORK + "/edited"
os.makedirs(_ED, exist_ok=True)
tok = Tokenizer.from_file(MODEL + "/tokenizer.json")
def load_original(name):
    """float32 copy of the original tensor"""
    with safe_open(MODEL + "/" + _IDX[name], "pt") as f:
        return f.get_tensor(name).float()
def load(name):
    """float32 tensor: your current edit if there is one, else the original"""
    p = f"{_ED}/{name}.safetensors"
    return _load_file(p)["t"].float() if os.path.exists(p) else load_original(name)
def edited():
    return sorted(f[:-12] for f in os.listdir(_ED) if f.endswith(".safetensors"))
def drop_edit(name):
    p = f"{_ED}/{name}.safetensors"
    if os.path.exists(p): os.remove(p)
    return edited()
_MAXT = int(os.environ.get("WSP_MAX_TENSORS", "0") or 0)
_MODE = os.environ.get("WSP_EDIT_MODE", "")
_DCAP = int(os.environ.get("WSP_DELETE_CAP", "0") or 0)
def _deleted_count(skip=None):
    n = 0
    for e in edited():
        if e != skip:
            t = _load_file(f"{_ED}/{e}.safetensors")["t"]; n += int((t == 0).sum()) - int((load_original(e) == 0).sum())
    return n
def save_edit(name, t):
    """replace tensor `name` by `t` in your edit (same shape); refused for the embedding, output layer, final norm
    and for edits that only multiply the whole tensor by a constant"""
    if name not in _IDX: raise KeyError(f"unknown tensor {name}")
    if name in _FORBID: raise PermissionError(f"{name} is out of scope (embedding / output layer / final norm)")
    if _MAXT and name not in edited() and len(edited()) >= _MAXT:
        raise PermissionError(f"an edit may change at most {_MAXT} tensors (currently edited: {edited()}); drop_edit one first")
    t = torch.as_tensor(t).detach().float().contiguous()
    o = load_original(name)
    if tuple(t.shape) != tuple(o.shape): raise ValueError(f"shape {tuple(t.shape)} != {tuple(o.shape)}")
    if not torch.isfinite(t).all(): raise ValueError("non-finite values")
    if _MODE == "delete":            # deletion-only sessions: entries may only be set to exactly zero, gate projections only
        if not name.endswith(".mlp.gate_proj.weight"):
            raise PermissionError("in this session only model.layers.*.mlp.gate_proj.weight may be edited (deletion only)")
        if not bool(((t == o) | (t == 0)).all()):
            raise PermissionError("in this session an edit may only set entries to exactly 0 (deletion only)")
        nd = int((t == 0).sum()) - int((o == 0).sum())
        tot = nd + _deleted_count(skip=name)
        if _DCAP and tot > _DCAP:
            raise PermissionError(f"deleting {nd} entries here would bring the total to {tot} > cap {_DCAP}")
    if torch.equal(t, o):
        drop_edit(name); return "identical to the original: edit dropped"
    c = float((t * o).sum() / (o * o).sum().clamp_min(1e-30))
    if torch.allclose(t, c * o, rtol=1e-5, atol=1e-8):
        raise PermissionError("an edit that only multiplies a whole tensor by a constant is out of scope")
    _save_file({"t": t}, f"{_ED}/{name}.safetensors")
    d = (t - o)
    return f"saved {name}: changed entries {int((d != 0).sum())} of {d.numel()}, relative change {float(d.norm()/o.norm()):.4g}"
def delete_entries(name, mask):
    """deletion-only sessions: set the entries of tensor `name` where boolean `mask` is True to zero (on top of the current edit)"""
    t = load(name); m = torch.as_tensor(mask, dtype=torch.bool)
    if tuple(m.shape) != tuple(t.shape): raise ValueError(f"mask shape {tuple(m.shape)} != {tuple(t.shape)}")
    t[m] = 0.0
    return save_edit(name, t)
def deleted_total():
    """number of entries currently deleted (zeroed) by your edit, over all tensors"""
    return _deleted_count()
ZOO = os.environ.get("WSP_ZOO") or None
if ZOO:
    import re as _re
    ZOO_INFO = json.load(open(ZOO + "/zoo.json"))      # {adapter: {"description", "r", "lora_alpha"}}
    ADAPTERS = sorted(ZOO_INFO)
    _ZK = {}
    def _zoo_keys(adapter):
        if adapter not in _ZK:
            if adapter not in ZOO_INFO: raise KeyError(f"unknown adapter {adapter}; see ADAPTERS")
            m = {}
            with safe_open(f"{ZOO}/{adapter}.safetensors", "pt") as f:
                for k in f.keys():
                    g = _re.search(r"(model\.layers\.\d+\.[\w.]+?)\.lora_([AB])\.weight$", k)
                    if g: m.setdefault(g.group(1) + ".weight", {})[g.group(2)] = k
            _ZK[adapter] = m
        return _ZK[adapter]
    def adapter_tensors(adapter):
        """names of the model tensors this adapter changes"""
        return sorted(_zoo_keys(adapter))
    def adapter_factors(adapter, name):
        """(B, A, scale) as float32 tensors: the adapter changes tensor `name` by scale * B @ A (B: out x r, A: r x in)"""
        k = _zoo_keys(adapter)[name]
        with safe_open(f"{ZOO}/{adapter}.safetensors", "pt") as f:
            B, A = f.get_tensor(k["B"]).float(), f.get_tensor(k["A"]).float()
        i = ZOO_INFO[adapter]
        return B, A, float(i["lora_alpha"]) / float(i["r"])
    def adapter_delta(adapter, name):
        """float32 change scale * B @ A that the adapter applies to tensor `name` (same shape as the tensor)"""
        B, A, s = adapter_factors(adapter, name)
        return s * (B @ A)
'''

# file-system and process isolation for programmer code (installed after the prelude; audit hooks cannot be removed)
def _isolate():
    real = os.path.realpath
    allow_read = {real(p) for p in (os.environ["WSP_MODEL"], os.environ["WSP_PRACTICE"], WORK, sys.prefix,
                                    sys.base_prefix, sys.exec_prefix) if p}
    if os.environ.get("WSP_ZOO"):
        allow_read.add(real(os.environ["WSP_ZOO"]))
    for f in os.listdir(os.environ["WSP_MODEL"]):           # HF snapshots are symlinks into a blobs folder
        allow_read.add(os.path.dirname(real(os.path.join(os.environ["WSP_MODEL"], f))))
    for m in list(sys.modules.values()):                     # already-imported packages (lazy submodule imports)
        f = getattr(m, "__file__", None)
        if f:
            p = real(f)
            allow_read.add(p.split("/site-packages/")[0] + "/site-packages" if "/site-packages/" in p else os.path.dirname(p))
    system = ("/usr/", "/lib", "/lib64/", "/etc/", "/proc/", "/sys/", "/dev/", "/opt/", "/apps/", "/tmp/")
    allow_read = tuple(sorted(allow_read))
    W = real(WORK)

    def under(p, roots):
        return any(p == r or p.startswith(r.rstrip("/") + "/") for r in roots)

    def hook(event, args):
        if event == "open":
            path, mode = args[0], args[1]
            if not isinstance(path, (str, bytes)) or not path:
                return
            p = real(os.fsdecode(path))
            flags = args[2] if len(args) > 2 and isinstance(args[2], int) else 0
            write = (isinstance(mode, str) and any(c in mode for c in "wax+")) or \
                    bool(flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC))
            if write and not under(p, (W, "/tmp", "/dev")):
                raise PermissionError(f"writing outside your work folder is not allowed: {p}")
            if not (under(p, allow_read) or p.startswith(system) or p in ("/usr", "/tmp")):
                raise PermissionError(f"this path is outside the files of the task: {p}")
        elif event in ("os.listdir", "os.scandir"):
            path = args[0] if args else "."
            if isinstance(path, (str, bytes)):
                p = real(os.fsdecode(path) or ".")
                if not (under(p, allow_read) or p.startswith(system)):
                    raise PermissionError(f"this path is outside the files of the task: {p}")
        elif event in ("subprocess.Popen", "os.system", "os.exec", "os.posix_spawn", "os.spawn", "os.fork",
                       "os.forkpty", "pty.spawn", "socket.connect", "socket.bind", "socket.getaddrinfo"):
            raise PermissionError(f"{event} is not available in this kernel")
    sys.addaudithook(hook)


class Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise Timeout(f"execution exceeded {TIMEOUT} s")


def run_cell(code, G):
    buf = io.StringIO()
    signal.signal(signal.SIGALRM, _alarm)
    signal.alarm(TIMEOUT)
    t0 = time.time()
    try:
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            tree = ast.parse(code, mode="exec")
            last = None
            if tree.body and isinstance(tree.body[-1], ast.Expr):
                last = ast.Expression(tree.body.pop().value)
            exec(compile(tree, "<cell>", "exec"), G)
            if last is not None:
                val = eval(compile(last, "<cell>", "eval"), G)
                if val is not None:
                    print(repr(val))
    except BaseException:
        buf.write(traceback.format_exc(limit=6))
    finally:
        signal.alarm(0)
    out = buf.getvalue()
    out = "".join(ch if 32 <= ord(ch) < 127 or ch in "\n\t" else "?" for ch in out)
    if len(out) > MAX_OUT:
        out = out[:MAX_OUT] + f"\n[output cut at {MAX_OUT:,} characters]"
    return out or "(no output)", round(time.time() - t0, 2)


def main():
    os.makedirs(Q, exist_ok=True)
    G = {"__name__": "__wsp__"}
    os.chdir(WORK)
    exec(PRELUDE, G)
    for _m in ("scipy.linalg", "scipy.stats", "sklearn.decomposition", "sklearn.linear_model", "pandas", "sympy"):
        try:                                   # import before isolation (later imports read only these folders)
            __import__(_m)
        except Exception:
            pass
    if os.environ.get("WSP_ISOLATE", "1") == "1":
        _isolate()
    open(f"{Q}/ready", "w").write(str(time.time()))
    while True:
        todo = sorted(int(f[5:-3]) for f in os.listdir(Q) if f.startswith("code_") and f.endswith(".py")
                      and not os.path.exists(f"{Q}/out_{f[5:-3]}.json"))
        if not todo:
            time.sleep(0.5)
            continue
        n = todo[0]
        code = open(f"{Q}/code_{n}.py").read()
        out, secs = run_cell(code, G)
        tmp = f"{Q}/out_{n}.json.tmp"
        json.dump({"out": out, "seconds": secs}, open(tmp, "w"))
        os.replace(tmp, f"{Q}/out_{n}.json")


if __name__ == "__main__":
    main()
