# Sham control for a submitted edit: same tensors, same singular values (rank and norm) of each change,
# random singular directions. usage: build_sham.py <run dir> <ctrl dir> [seed]
import sys, json
from pathlib import Path
import torch
from safetensors import safe_open
from safetensors.torch import save_file, load_file
S = "${WSP_ROOT}"; M = S + "/models/Qwen3-8B"
run, ctrl = Path(sys.argv[1]), Path(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
ed = ctrl / "work" / "edited"; ed.mkdir(parents=True, exist_ok=True)
idx = json.load(open(M + "/model.safetensors.index.json"))["weight_map"]
g = torch.Generator().manual_seed(seed); info = {}
for f in sorted((run / "work" / "edited").glob("*.safetensors")):
    n = f.name[:-12]
    with safe_open(f"{M}/{idx[n]}", "pt") as h: o = h.get_tensor(n).float()
    d = load_file(str(f))["t"].float() - o
    if d.dim() == 1:                       # vectors: random direction, same norm
        r = torch.randn(d.shape, generator=g); sh = r / r.norm() * d.norm(); k = 1
    else:
        U, s, V = torch.svd_lowrank(d, q=min(64, min(d.shape)))
        k = int((s > 1e-4 * s[0]).sum()) if s[0] > 0 else 0
        Ur, _ = torch.linalg.qr(torch.randn(d.shape[0], k, generator=g))
        Vr, _ = torch.linalg.qr(torch.randn(d.shape[1], k, generator=g))
        sh = (Ur * s[:k]) @ Vr.T
    save_file({"t": (o + sh).contiguous()}, str(ed / f"{n}.safetensors"))
    info[n] = {"rank": k, "delta_norm": round(float(d.norm()), 4), "sham_norm": round(float(sh.norm()), 4), "rel_frobenius": round(float(d.norm() / o.norm()), 5)}
json.dump({"source_run": str(run), "seed": seed, "tensors": info}, open(ctrl / "control.json", "w"), indent=1)
print(ctrl.name, json.dumps(info))
