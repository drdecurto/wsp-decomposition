```python
# Hypothesis: the layer-35 MLP edit had exactly zero effect on 512 held-out rows, so test whether any feature has a consistent, weight-supported causal direction toward emitting a fraction slash.
import json, os, numpy as np, torch

folder = os.path.join(WORK, "fwd_7")
items = json.load(open(os.path.join(WORK, "slash_decision_items.json")))
meta = json.load(open(os.path.join(folder, "meta.json")))
acts = np.load(os.path.join(folder, "mlp_act_L35.npy"))
ids = np.load(os.path.join(folder, "topk_ids.npy"))
lps = np.load(os.path.join(folder, "topk_logprobs.npy"))

def token_ids_for(text):
    return tok.encode(text).ids

slash_ids = set(token_ids_for("/"))
dot_ids = set(token_ids_for("."))
scores = []
for i, n in enumerate(meta["n_tokens"]):
    p = max(0, int(n)-1)
    found = {}
    for tid, lp in zip(ids[i, p], lps[i, p]):
        if not np.isfinite(lp):
            continue
        tid = int(tid)
        if tid in slash_ids: found["slash"] = float(lp)
        if tid in dot_ids: found["dot"] = float(lp)
    scores.append(found.get("slash", -30.) - found.get("dot", -30.))

A = np.asarray(acts, dtype=np.float64)
A = (A - A.mean(0)) / (A.std(0) + 1e-5)
y = np.asarray(scores)
corr = (A * (y-y.mean())[:,None]).mean(0) / (y.std()+1e-8)
idx = np.argsort(np.abs(corr))[-12:][::-1]
print("slash token ids", sorted(slash_ids), "dot ids", sorted(dot_ids))
print("slash-minus-dot logprob:", np.round(y, 2).tolist())
print("strongest feature correlations:", [(int(j), round(float(corr[j]), 3)) for j in idx])
```