# Functional tests: Theta reconstruction and Theta-routed edits on Qwen3-8B down_proj tensors, written as eval controls.
#  th_recon_L28   : L28 down_proj replaced by D(E(W))
#  th_recon_all36 : all 36 down_proj replaced by D(E(W))
#  th_route_zoo   : W + D(E(W + Dz)) - D(E(W)), Dz = the weight-space zoo-mean edit c_all36_v4c4x (+.159 held-out)
#  th_route_gauss : same routing for a Gaussian delta with the same per-tensor norm as Dz
import sys, json, os
sys.path.insert(0, "${WSP_ROOT}/wsp/h")
import torch, thetalib as th
from pathlib import Path
from safetensors import safe_open
from safetensors.torch import save_file
S = "${WSP_ROOT}"; W_ = S + "/wsp"; M = S + "/models/Qwen3-8B"
idx = json.load(open(M + "/model.safetensors.index.json"))["weight_map"]
src = Path(W_ + "/controls/c_all36_v4c4x/work/edited")
def W(n):
    with safe_open(f"{M}/{idx[n]}", "pt") as f: return f.get_tensor(n).float()
def E(n):
    with safe_open(str(src / f"{n}.safetensors"), "pt") as f: return f.get_tensor(list(f.keys())[0]).float()
outs = {c: Path(W_ + f"/controls/{c}/work/edited") for c in ["th_recon_L28", "th_recon_all36", "th_route_zoo", "th_route_gauss"]}
for o in outs.values(): o.mkdir(parents=True, exist_ok=True)
p = th.load(sys.argv[1] if len(sys.argv) > 1 else "3B", dtype=torch.float32); g = torch.Generator().manual_seed(0); stats = []
names = [f"model.layers.{i}.mlp.down_proj.weight" for i in range(36)]
assert all((src / f"{n}.safetensors").exists() for n in names), "zoo control missing tensors"
save = lambda c, n, t: save_file({"t": t.to(torch.bfloat16).contiguous()}, str(outs[c] / f"{n}.safetensors"))
for n in names:
    w0 = W(n); we = E(n); dz = we - w0
    z0, win = th.encode(p, {n: w0}); d0 = th.decode(p, z0, win, {n: w0})[n]
    z1, _ = th.encode(p, {n: we}); d1 = th.decode(p, z1, win, {n: w0})[n]
    G = torch.randn(w0.shape, generator=g); G *= dz.norm() / G.norm()
    z2, _ = th.encode(p, {n: w0 + G}); d2 = th.decode(p, z2, win, {n: w0})[n]
    save("th_recon_all36", n, d0)
    if n == "model.layers.28.mlp.down_proj.weight": save("th_recon_L28", n, d0)
    save("th_route_zoo", n, w0 + d1 - d0); save("th_route_gauss", n, w0 + d2 - d0)
    R = d1 - d0; pg = ((R.flatten() @ dz.flatten()) / dz.norm() ** 2).item()
    st = dict(t=n, dz_rel=(dz.norm() / w0.norm()).item(), recon_rel=((d0 - w0).norm() / w0.norm()).item(),
              route_rel=(R.norm() / w0.norm()).item(), proj_gain=pg, cos=torch.nn.functional.cosine_similarity(R.flatten(), dz.flatten(), dim=0).item())
    stats.append(st); print(st, flush=True)
for c, o in outs.items():
    json.dump({"method": c, "theta": sys.argv[1] if len(sys.argv) > 1 else "3B", "source_edit": "c_all36_v4c4x"}, open(o.parent.parent / "control_0.json", "w"))
json.dump(stats, open(S + "/theta/controls_stats.json", "w"), indent=1)
