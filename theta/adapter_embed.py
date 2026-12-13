# Embed LoRA adapters with Theta (adapter-native tokens, our LAPE vectors): mean latent per adapter (+ per module type).
import sys, json, glob, os
sys.path.insert(0, "${WSP_ROOT}/wsp/h")
import torch, thetalib as th
from safetensors.torch import load_file
from theta.lape import layer_string
S = "${WSP_ROOT}"; T = S + "/theta"
strings = json.load(open(T + "/lape_lora_index.json")); vec = load_file(T + "/lape_lora.safetensors")["embeddings"]
lut = dict(zip(strings, vec.float().unbind()))
ads = {os.path.basename(f)[:-12]: f for f in glob.glob(S + "/wsp/zoo8b/*.safetensors")}
for r in ["rft_self_s1", "rft_selfdup_s1", "rft_teacher_s1", "dpov2_mined", "dpo_onp", "sftv2_mined_s1"]:
    if os.path.exists(f"{S}/runs/{r}/adapter_model.safetensors"): ads["run:" + r] = f"{S}/runs/{r}/adapter_model.safetensors"
size = sys.argv[1] if len(sys.argv) > 1 else "3B"; p = th.load(size, dtype=torch.float32)
OUT = T + f"/adapter_emb_{size}.pt"; out = torch.load(OUT) if os.path.exists(OUT) else {}
for name, f in sorted(ads.items()):
    if name in out: continue
    sd = {k: v.float() for k, v in load_file(f).items()}
    sd = {k.replace(".default.", "."): v for k, v in sd.items()}
    lape = {k: lut[layer_string(k, tuple(v.shape))] for k, v in sd.items()}
    w = p.prepare_state(sd, lape)
    z = torch.stack(p.model.encode([x.tokens for x in w], [x.pos for x in w], signals=[x.signals for x in w], batch_size=16))
    m = torch.stack([x.mask.any(-1) for x in w])            # valid tokens
    zt = z[m]                                                 # [n_tokens, 128]
    # per-module means using token layer index -> key
    keys = list(sd.keys()); lay = torch.stack([x.pos[..., 0] for x in w])[m].long()
    per = {}
    for mod in ["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"]:
        for ab in ["lora_A", "lora_B"]:
            sel = torch.tensor([i for i, k in enumerate(keys) if mod in k and ab in k])
            mk = torch.isin(lay, sel); per[f"{mod}.{ab}"] = zt[mk].mean(0)
    rec = th.decode(p, z, w, sd); r2 = sum(th.r2(sd[k], rec[k]) for k in keys) / len(keys)
    out[name] = {"mean": zt.mean(0), "std": zt.std(0), **{"m." + k: v for k, v in per.items()}}
    out[name]["recon_r2"] = torch.tensor(r2); torch.save(out, OUT)
    print(name, "tokens", zt.shape[0], "recon_r2_mean %.3f" % r2, flush=True)
