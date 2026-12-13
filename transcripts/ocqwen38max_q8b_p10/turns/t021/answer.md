```python
# Hypothesis: the valid last position is n_tokens[i]-1, not the padded -1; inspect top-k there.
import numpy as np, json, os
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
fwd = os.path.join(work, "fwd_2")
meta = json.load(open(os.path.join(fwd, "meta.json")))
topk_ids = np.load(os.path.join(fwd, "topk_ids.npy"))
topk_lp = np.load(os.path.join(fwd, "topk_logprobs.npy"))
labels = json.load(open(os.path.join(work, "tf_labels.json")))
n_tokens = meta["n_tokens"]
print("n_tokens:", n_tokens)

def tokstr(tid):
    return tok.decode([int(tid)])

for i, lab in enumerate(labels):
    pos = n_tokens[i] - 1
    row = topk_ids[i, pos, :]
    lps = topk_lp[i, pos, :]
    toks=[]
    for tid, lp in zip(row, lps):
        if int(tid) < 0 or np.isnan(lp): continue
        toks.append((tokstr(int(tid)), float(lp)))
    print(f"\n{lab['group']} {lab['id']} gold={lab['gold_value']}")
    print("  top10:", [(repr(t), round(lp,2)) for t,lp in toks[:10]])
```