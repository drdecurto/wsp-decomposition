```python
# Hypothesis: use predefined tok to decode fwd_2 top-k at final position and compare fraction-group vs decimal-group next-token preferences.
import json, pathlib, numpy as np, collections

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
labels = json.loads((WORK/"tf_labels.json").read_text())
d = WORK/"fwd_2"
lp = np.load(d/"token_logprobs.npy")
topk_ids = np.load(d/"topk_ids.npy")
topk_lp = np.load(d/"topk_logprobs.npy")
print("shapes", lp.shape, topk_ids.shape, topk_lp.shape)

# tok is predefined in kernel per problem statement
def dec(tid):
    return tok.decode([int(tid)])

for i, lab in enumerate(labels):
    # topk at last valid position: arrays width n+1? lp length n-1, topk length n+1? Use last non-all -1 row.
    # Find last row with any token != -1
    rows = topk_ids[i]
    valid_rows = np.where((rows != -1).any(axis=1))[0]
    t = valid_rows[-1]
    toks = topk_ids[i,t]
    scores = topk_lp[i,t]
    decoded = [(dec(t2), float(s)) for t2,s in zip(toks[:8], scores[:8]) if int(t2) != -1]
    print(i, lab["group"], lab["key"], lab["gold_value"][:12], "final_pos", t, decoded[:6])
```