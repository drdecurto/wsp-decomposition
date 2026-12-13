```python
# Hypothesis: the top-k next-token distribution at the final position reveals whether the model starts with a digit (decimal) vs. an exact rational.
import numpy as np, json, os
from fractions import Fraction
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
fwd = os.path.join(work, "fwd_2")
topk_ids = np.load(os.path.join(fwd, "topk_ids.npy"))
topk_lp = np.load(os.path.join(fwd, "topk_logprobs.npy"))
labels = json.load(open(os.path.join(work, "tf_labels.json")))

def tokstr(tid):
    s = tok.decode([int(tid)])
    return s

def num_digits(numer_str):
    try:
        f = Fraction(numer_str)
        return len(str(f.numerator))
    except Exception:
        return len(str(numer_str).split("/")[0])

for i, lab in enumerate(labels):
    ntok = topk_ids.shape[1] - 1  # meta note: topk has length n incl last? shape is 315 vs tl 314
    # find actual last valid index: topk_ids padded? last row may be zeros; use n_tokens from meta
    ids = topk_ids[i, -1, :]
    lps = topk_lp[i, -1, :]
    # filter obviously padded (all zero lp?) 
    toks = []
    for tid, lp in zip(ids, lps):
        s = tokstr(tid)
        toks.append((s, float(lp)))
    print(f"\n{lab['group']} {lab['id']} key={lab['key']} gold={lab['gold_value']}")
    print("  top10:", [(repr(t), round(lp,2)) for t,lp in toks[:10]])
```