# Smoke: (1) reconstruction fidelity on Qwen3-8B tensors per Theta size; (2) does Theta "see" a fine-tuning delta?
import sys, json, time, re
sys.path.insert(0, "${WSP_ROOT}/wsp/h")
import torch, thetalib as th
from safetensors import safe_open
S = "${WSP_ROOT}"; M = S + "/models/Qwen3-8B"; Z = S + "/wsp/zoo8b"
idx = json.load(open(M + "/model.safetensors.index.json"))["weight_map"]
def W(name):
    with safe_open(f"{M}/{idx[name]}", "pt") as f: return f.get_tensor(name)
def lora_delta(ad, name):
    zoo = json.load(open(Z + "/zoo.json")); base = name[:-len(".weight")]
    with safe_open(f"{Z}/{ad}.safetensors", "pt") as f:
        ks = {k for k in f.keys() if base + "." in k + "."}
        A = f.get_tensor([k for k in f.keys() if k.endswith(base + ".lora_A.weight")][0]).float()
        B = f.get_tensor([k for k in f.keys() if k.endswith(base + ".lora_B.weight")][0]).float()
    return (zoo[ad]["lora_alpha"] / zoo[ad]["r"]) * (B @ A)
with safe_open(f"{Z}/v2_mined_s1.safetensors", "pt") as f: print("adapter key example:", list(f.keys())[:2], f.get_tensor(list(f.keys())[0]).shape)
names = ["model.layers.28.mlp.down_proj.weight", "model.layers.28.mlp.gate_proj.weight", "model.layers.28.self_attn.q_proj.weight",
         "model.layers.14.mlp.down_proj.weight", "model.layers.35.mlp.down_proj.weight", "model.layers.0.self_attn.q_proj.weight",
         "model.layers.28.self_attn.k_proj.weight"]
res = {"fidelity": {}, "delta": {}}
for size in sys.argv[1].split(","):
    p = th.load(size)
    for n in names:
        w0 = W(n).float(); t = time.time(); z, win = th.encode(p, {n: w0}); rec = th.decode(p, z, win, {n: w0})[n]; dt = time.time() - t
        rel = ((rec - w0).norm() / w0.norm()).item()
        res["fidelity"][f"{size}|{n}"] = dict(r2=round(th.r2(w0, rec), 4), rel_err=round(rel, 4), windows=len(win), sec=round(dt, 1))
        print(size, n, res["fidelity"][f"{size}|{n}"], flush=True)
    if size == "3B" or size == sys.argv[1].split(",")[-1]:
        n = "model.layers.28.mlp.down_proj.weight"; w0 = W(n).float(); z0, win = th.encode(p, {n: w0}); d0 = th.decode(p, z0, win, {n: w0})[n]
        for ad in ["v2_mined_s1", "v4c_8b_s1", "v2_random_s1"]:
            try: D = lora_delta(ad, n)
            except Exception as e: print("skip", ad, e); continue
            for s in [1, 4, 16]:
                z1, _ = th.encode(p, {n: w0 + s * D}); d1 = th.decode(p, z1, win, {n: w0})[n]
                R = d1 - d0; Ds = s * D
                cos = torch.nn.functional.cosine_similarity(R.flatten(), Ds.flatten(), dim=0).item()
                rec = dict(delta_rel=round((Ds.norm() / w0.norm()).item(), 5), dz_rel=round(((z1 - z0).norm() / z0.norm()).item(), 5),
                           resid_cos=round(cos, 4), resid_gain=round((R.norm() / Ds.norm()).item(), 4),
                           proj_gain=round(((R.flatten() @ Ds.flatten()) / (Ds.norm() ** 2)).item(), 4))
                res["delta"][f"{size}|{ad}|x{s}"] = rec; print(size, ad, s, rec, flush=True)
    del p; torch.cuda.empty_cache()
json.dump(res, open(S + "/theta/smoke.json", "w"), indent=1)
