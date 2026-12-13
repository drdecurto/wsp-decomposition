```python
# Hypothesis: identify whether pool="last" hidden states correspond to the decision position (pre-EOS) by comparing lm_head logits to topk rows.
import json, pathlib, numpy as np, torch, collections

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
d = WORK/"fwd_4"
labels = json.loads((WORK/"tf4_labels.json").read_text())
lp = np.load(d/"token_logprobs.npy")
topk_ids = np.load(d/"topk_ids.npy")
topk_lp = np.load(d/"topk_logprobs.npy")
h36 = np.load(d/"hidden_L36.npy")

# load lm_head once
LM = load_original("lm_head.weight")  # (V,4096)
print("lm_head", LM.shape)

# decision position per row
tdec = []
for i in range(lp.shape[0]):
    nz = np.where(~np.isnan(lp[i]))[0]
    tdec.append(nz[-1])
tdec = np.array(tdec)

# compute logits from h36 for first 8 rows
H = torch.from_numpy(h36[:16]).float()
logits = H @ LM.t()  # (16, V)
vals, ids = torch.topk(logits, 6, dim=-1)

def dec(tid): return tok.decode([int(tid)])

for i in range(12):
    t = tdec[i]
    print("\nitem", i, labels[i]["class"], "tdec", t)
    print("  h36 logits:", [(dec(x), float(y)) for x,y in zip(ids[i], vals[i])])
    row_pre = [(dec(x), float(y)) for x,y in zip(topk_ids[i,t,:6], topk_lp[i,t,:6]) if int(x)!=-1]
    row_post = [(dec(x), float(y)) for x,y in zip(topk_ids[i,t+1,:6], topk_lp[i,t+1,:6]) if int(x)!=-1]
    print("  topk pre :", row_pre)
    print("  topk post:", row_post)
```