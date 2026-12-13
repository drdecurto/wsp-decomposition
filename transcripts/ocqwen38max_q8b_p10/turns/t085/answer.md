```python
# Hypothesis: determine exact alignment between tf sequences and topk arrays by matching completion tokens for item 0; this fixes which position is the decision point.
import json, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
items = json.load(open(work+"/tf4_items.json"))
meta = json.load(open(work+"/fwd_4/meta.json"))
n_tokens = np.array(meta["n_tokens"])
topk_ids = np.load(work+"/fwd_4/topk_ids.npy")
comp = items[0]["completion"]
ct = tok.encode(comp, add_special_tokens=False).ids
print("completion tokens:", [(x, tok.decode([x])) for x in ct])
n = n_tokens[0]
print("n_tokens", n)
# For each possible offset, check how often top1 at t equals token at t+offset in completion tail
for off in range(-3, 4):
    hits=0; tot=0
    for j,x in enumerate(ct):
        t = j - off
        if 0 <= t < topk_ids.shape[1]:
            tot+=1
            if int(topk_ids[0,t,0])==x: hits+=1
    print("offset", off, "top1 matches", hits, "/", tot)
```