# Smoke 2 (fp32): noise floor, and how Theta's encode->decode maps small weight deltas of different kinds (matched norm).
import sys, json
sys.path.insert(0, "${WSP_ROOT}/wsp/h")
import torch, thetalib as th
from safetensors import safe_open
S = "${WSP_ROOT}"; M = S + "/models/Qwen3-8B"; Z = S + "/wsp/zoo8b"
idx = json.load(open(M + "/model.safetensors.index.json"))["weight_map"]; zoo = json.load(open(Z + "/zoo.json"))
def W(n):
    with safe_open(f"{M}/{idx[n]}", "pt") as f: return f.get_tensor(n).float()
def lora_delta(ad, n):
    b = n[:-len(".weight")]
    with safe_open(f"{Z}/{ad}.safetensors", "pt") as f:
        A = f.get_tensor(f"base_model.model.{b}.lora_A.weight").float(); B = f.get_tensor(f"base_model.model.{b}.lora_B.weight").float()
    return (zoo[ad]["lora_alpha"] / zoo[ad]["r"]) * (B @ A)
res = {}
n = sys.argv[2] if len(sys.argv) > 2 else "model.layers.28.mlp.down_proj.weight"
for size in sys.argv[1].split(","):
    p = th.load(size, dtype=torch.float32); w0 = W(n)
    z0, win = th.encode(p, {n: w0}); d0 = th.decode(p, z0, win, {n: w0})[n]
    z0b, _ = th.encode(p, {n: w0}); d0b = th.decode(p, z0b, win, {n: w0})[n]
    res[f"{size}|noise_floor"] = dict(rel=((d0b - d0).norm() / w0.norm()).item(), r2=th.r2(w0, d0))
    print(size, res[f"{size}|noise_floor"], flush=True)
    L = lora_delta("v2_mined_s1", n); nrm = L.norm(); g = torch.Generator().manual_seed(0)
    ads = [a for a in zoo if a not in ("v2_mined_s1",)][:36]
    zm = sum(lora_delta(a, n) for a in ads if True) / len(ads)
    kinds = {"lora_v2mined": L,
             "zoo_mean36": zm * (nrm / zm.norm()),
             "gauss_full": torch.randn(w0.shape, generator=g),
             "gauss_rank16": torch.randn(w0.shape[0], 16, generator=g) @ torch.randn(16, w0.shape[1], generator=g),
             "row_scale": w0 * torch.randn(w0.shape[0], 1, generator=g),
             "lora_v2mined_permuted": L[torch.randperm(L.shape[0], generator=g)]}
    for k, D in kinds.items():
        D = D * (nrm / D.norm())
        for s in [1, 4, 16]:
            Ds = s * D; z1, _ = th.encode(p, {n: w0 + Ds}); R = th.decode(p, z1, win, {n: w0})[n] - d0
            pg = ((R.flatten() @ Ds.flatten()) / Ds.norm() ** 2).item(); orth = (R - pg * Ds).norm() / Ds.norm()
            r = dict(delta_rel=round((Ds.norm() / w0.norm()).item(), 5), proj_gain=round(pg, 4), orth_over_delta=round(orth.item(), 4),
                     cos=round(torch.nn.functional.cosine_similarity(R.flatten(), Ds.flatten(), dim=0).item(), 4),
                     dz_rel=round(((z1 - z0).norm() / z0.norm()).item(), 5))
            res[f"{size}|{k}|x{s}"] = r; print(size, k, s, r, flush=True)
    del p; torch.cuda.empty_cache()
json.dump(res, open(S + "/theta/smoke2.json", "w"), indent=1)
