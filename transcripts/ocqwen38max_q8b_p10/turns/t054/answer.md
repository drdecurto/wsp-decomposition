```python
# Hypothesis: align topk positions with completion tokens by comparing encoded completion length to n_tokens; identify the exact decision row for each item.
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

diffs=collections.Counter()
for i in range(20):
    C = len(enc(items[i]["completion"]))
    diffs[int(ntok[i]-C)] += 1
print("n_tokens - len(completion) over first 20:", dict(diffs))

all_diffs=[]
for i in range(len(items)):
    C = len(enc(items[i]["completion"]))
    all_diffs.append(int(ntok[i]-C))
print("all diffs:", collections.Counter(all_diffs))

# For item 1, inspect last rows
i=1
C = len(enc(items[i]["completion"]))
n = ntok[i]
P = n - C
comp_ids = enc(items[i]["completion"])
print("\nitem", i, "n", n, "C", C, "P", P)
print("last completion ids:", comp_ids[-6:], [dec(t) for t in comp_ids[-6:]])
for t in range(n-6, min(n+1, topk_ids.shape[1])):
    toks = topk_ids[i,t]; sc=topk_lp[i,t]
    row = [(dec(x), float(y)) for x,y in zip(toks[:6], sc[:6]) if int(x)!=-1]
    print("row", t, row[:5])

# Also check lp at final positions vs actual completion tokens
print("\nlp last:", lp[i, n-4:n-1])
```