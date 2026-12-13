```python
# Hypothesis: restoring MODEL string fixes load_original; normalized hidden_L36 should match decision-position topk, enabling layer-35 activation analysis.
MODEL = "$WSP_ROOT/models/Qwen3-8B"

import json, pathlib, numpy as np, torch

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
d = WORK/"fwd_4"
labels = json.loads((WORK/"tf4_labels.json").read_text())
lp = np.load(d/"token_logprobs.npy")
topk_ids = np.load(d/"topk_ids.npy")
topk_lp = np.load(d/"topk_logprobs.npy")
h36 = np.load(d/"hidden_L36.npy")
mlp35 = np.load(d/"mlp_act_L35.npy")

LM = load_original("lm_head.weight")
norm_w = FINAL_NORM_W
eps = CONFIG.get("rms_norm_eps", 1e-6)
print("LM", tuple(LM.shape), "norm_w", tuple(norm_w.shape), "eps", eps)

tdec=[]
for i in range(lp.shape[0]):
    nz=np.where(~np.isnan(lp[i]))[0]; tdec.append(nz[-1])
tdec=np.array(tdec)

def rmsnorm_torch(x, w, eps):
    var = x.pow(2).mean(-1, keepdim=True)
    return x * torch.rsqrt(var + eps) * w

def dec(tid): return tok.decode([int(tid)])

Hn = rmsnorm_torch(torch.from_numpy(h36[:12]).float(), norm_w, eps)
logits = Hn @ LM.t()
vals, ids = torch.topk(logits, 8, dim=-1)

for i in range(12):
    t=tdec[i]
    top_dec = [(dec(x), float(y)) for x,y in zip(topk_ids[i,t,:6], topk_lp[i,t,:6]) if int(x)!=-1]
    print(i, labels[i]["class"], "norm:", [(dec(x), float(y)) for x,y in zip(ids[i][:5], vals[i][:5])], "topk:", top_dec[:4])
```