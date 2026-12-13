# Compute Theta LAPE vectors for strings missing from the store (our Qwen3-8B LoRA keys) with Qwen3-Embedding-8B;
# first verify the recipe reproduces vectors that ARE in the store.
import sys, json, glob, random
T = "${WSP_ROOT}/theta"; sys.path.append(T + "/pylib"); sys.path.append(T + "/pylib_dif")
import torch
from transformers import AutoTokenizer, AutoModel
from safetensors import safe_open
from safetensors.torch import save_file
from theta.lape import LAYER_PROMPT, layer_string, LAPEStore
S = "${WSP_ROOT}"; EM = S + "/models/Qwen3-Embedding-8B"
tok = AutoTokenizer.from_pretrained(EM, padding_side="left"); model = AutoModel.from_pretrained(EM, torch_dtype=torch.bfloat16).cuda().eval()
@torch.inference_mode()
def embed(texts, bs=32):
    out = []
    for i in range(0, len(texts), bs):
        b = tok([LAYER_PROMPT + t for t in texts[i:i + bs]], padding=True, truncation=True, max_length=512, return_tensors="pt").to("cuda")
        h = model(**b).last_hidden_state[:, -1].float()
        v = h[:, :512]; out.append((v / v.norm(dim=1, keepdim=True)).cpu())
    return torch.cat(out)
store = LAPEStore(T + "/models/theta-3B/preprocessing")
known = [s for s in store.index if "model.layers." in s and ".weight" in s]; random.Random(0).shuffle(known); known = known[:64]
ref = torch.stack([store.embeddings[store.index[s]].float() for s in known]); ref = ref / ref.norm(dim=1, keepdim=True)
cos = (embed(known) * ref).sum(1); print("verify cos on 64 stored strings: mean %.4f min %.4f" % (cos.mean(), cos.min()), flush=True)
keys = {}
for f in glob.glob(S + "/wsp/zoo8b/*.safetensors"):
    with safe_open(f, "pt") as g:
        for k in g.keys(): keys[k] = tuple(g.get_slice(k).get_shape())
strings = sorted({layer_string(k, s) for k, s in keys.items()}); vec = embed(strings)
save_file({"embeddings": vec.half().contiguous()}, T + "/lape_lora.safetensors"); json.dump(strings, open(T + "/lape_lora_index.json", "w"))
print("lape strings", len(strings), "verify_cos_mean", cos.mean().item())
