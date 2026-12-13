```python
# Hypothesis: hidden_L36 logits match topk at decision position after applying final RMSNorm; verify and extract class-separated activations.
import json, pathlib, numpy as np, torch

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
d = WORK/"fwd_4"
labels = json.loads((WORK/"tf4_labels.json").read_text())
lp = np.load(d/"token_logprobs.npy")
topk_ids = np.load(d/"topk_ids.npy")
topk_lp = np.load(d/"topk_logprobs.npy")
h36 = np.load(d/"hidden_L36.npy")
LM = load_original("lm_head.weight")
norm_w = load_original("model.norm.weight")
eps = CONFIG.get("rms_norm_eps", 1e-6)

tdec=[]
for i in range(lp.shape[0]):
    nz=np.where(~np.isnan(lp[i]))[0]; tdec.append(nz[-1])
tdec=np.array(tdec)

def rmsnorm(x, w, eps):
    x = torch.from_numpy(x).float()
    var = x.pow(2).mean(-1, keepdim=True)
    x = x * torch.rsqrt(var + eps)
    return x * w

Hn = rmsnorm(h36[:12], norm_w, eps)
logits = Hn @ LM.t()
vals, ids = torch.topk(logits, 8, dim=-1)

def dec(tid): return tok.decode([int(tid)])

for i in range(12):
    t=tdec[i]
    print("\nitem", i, labels[i]["class"])
    print("  norm logits:", [(dec(x), float(y)) for x,y in zip(ids[i], vals[i])])
    print("  topk tdec :", [(dec(x), float(y)) for x,y in zip(topk_ids[i,t,:6], topk_lp[i,t,:6]) if int(x)!=-1])
```