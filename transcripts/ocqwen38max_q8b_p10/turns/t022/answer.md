```python
# Hypothesis: inspect top-k at the last few positions to understand why the last token looks like it is not the trailing quote.
import numpy as np, json, os
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
fwd = os.path.join(work, "fwd_2")
meta = json.load(open(os.path.join(fwd, "meta.json")))
topk_ids = np.load(os.path.join(fwd, "topk_ids.npy"))
topk_lp = np.load(os.path.join(fwd, "topk_logprobs.npy"))
tl = np.load(os.path.join(fwd, "token_logprobs.npy"))
n_tokens = meta["n_tokens"]

def tokstr(tid): return tok.decode([int(tid)])

i=0
n=n_tokens[i]
print("n_tokens:", n, "tl row nonnan count:", np.sum(~np.isnan(tl[i])))
for pos in range(n-4, n):
    row = topk_ids[i, pos, :]
    lps = topk_lp[i, pos, :]
    toks=[(tokstr(int(tid)), float(lp)) for tid,lp in zip(row,lps) if int(tid)>=0 and not np.isnan(lp)]
    print(f"\npos {pos} (next after token {pos}) tl[pos]=", tl[i,pos] if pos<tl.shape[1] else None)
    print(" top8:", [(repr(t), round(lp,2)) for t,lp in toks[:8]])
```