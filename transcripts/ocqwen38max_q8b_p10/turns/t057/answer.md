```python
# Hypothesis: sliding-window alignment of teacher-forced completion tokens against token_logprobs will locate the true decision position in fwd_4.
import json, pathlib, numpy as np, collections

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
d = WORK/"fwd_4"
labels = json.loads((WORK/"tf4_labels.json").read_text())
items = json.loads((WORK/"tf4_items.json").read_text())
meta = json.loads((d/"meta.json").read_text())
ntok = np.array(meta["n_tokens"])
lp = np.load(d/"token_logprobs.npy")
topk_ids = np.load(d/"topk_ids.npy")
topk_lp = np.load(d/"topk_logprobs.npy")

def enc(s): return tok.encode(s, add_special_tokens=False).ids
def dec(tid): return tok.decode([int(tid)])

def align(i, verbose=False):
    Cids = np.array(enc(items[i]["completion"]))
    C = len(Cids)
    n = ntok[i]
    # lp[t] predicts token at position t+1; positions 0..n-1.
    # If completion starts at position s, lp indices s-1 .. s+C-2 correspond to completion tokens.
    best = None
    for s in range(max(1, n-C-15), n-C+3):
        if s-1 < 0 or s+C-2 >= lp.shape[1]: continue
        vals = lp[i, s-1:s+C-1]
        if np.isnan(vals).any(): continue
        score = vals.sum()
        if best is None or score > best[0]:
            best = (score, s)
    if verbose:
        print("item", i, "n", n, "C", C, "best", best)
        if best:
            s=best[1]
            print("window lp:", lp[i, s-1:s+C-1])
            print("tokens:", [dec(t) for t in Cids])
    return best, Cids, C, n

for i in [0,1,3,160,240]:
    best, Cids, C, n = align(i, verbose=True)
    if best:
        s = best[1]
        tdec = s + C - 1  # position of last completion token
        row = topk_ids[i, tdec]
        sc = topk_lp[i, tdec]
        print("decision row", tdec, "next top:", [(dec(x), float(y)) for x,y in zip(row[:8], sc[:8]) if int(x)!=-1])
    print()
```