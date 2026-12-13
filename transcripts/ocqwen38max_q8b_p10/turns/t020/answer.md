```python
# Hypothesis: top-k at final position; handle padded ids by filtering valid token ids.
import numpy as np, json, os
from fractions import Fraction
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
fwd = os.path.join(work, "fwd_2")
topk_ids = np.load(os.path.join(fwd, "topk_ids.npy"))
topk_lp = np.load(os.path.join(fwd, "topk_logprobs.npy"))
labels = json.load(open(os.path.join(work, "tf_labels.json")))

def tokstr(tid):
    return tok.decode([int(tid)])

print("id dtype range:", topk_ids.min(), topk_ids.max())
for i, lab in enumerate(labels):
    row = topk_ids[i, -1, :]
    lps = topk_lp[i, -1, :]
    toks=[]
    for tid, lp in zip(row, lps):
        if int(tid) < 0 or np.isnan(lp): continue
        toks.append((tokstr(int(tid)), float(lp)))
    print(f"\n{lab['group']} {lab['id']} gold={lab['gold_value']}")
    print("  top10:", [(repr(t), round(lp,2)) for t,lp in toks[:10]])
```