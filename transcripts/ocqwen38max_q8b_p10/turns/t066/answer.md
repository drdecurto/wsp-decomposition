```python
# Hypothesis: at the last provided token, top-50 distributions reveal failure margins for '/', closing quote, and 'null'; quantify before editing.
import json, numpy as np, os
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels = json.load(open(work+"/tf4_labels.json"))
meta = json.load(open(work+"/fwd_4/meta.json"))
n_tokens = np.array(meta["n_tokens"])
topk_ids = np.load(work+"/fwd_4/topk_ids.npy")
topk_lp  = np.load(work+"/fwd_4/topk_logprobs.npy")
TOK = {"/":14, ".":13, '"':1, "?":30, "null":2921, " null":845}
targets = {c: {"slash":"/", "int_quote":'"', "null":"null", "fact_quote":'"'}[c] for c in ["slash","int_quote","null","fact_quote"]}
def last_pos_dist(i):
    t = n_tokens[i]-1
    ids = topk_ids[i,t]; lps = topk_lp[i,t]
    return ids, lps
for c in ["slash","int_quote","null","fact_quote"]:
    idx=[i for i,l in enumerate(labels) if l["class"]==c]
    tgt = TOK[targets[c]]
    ranks=[]; margins=[]; tops=[]
    for i in idx:
        ids,lps = last_pos_dist(i)
        if tgt in ids:
            r = int(np.where(ids==tgt)[0][0]); ranks.append(r)
            glp = lps[r]
        else:
            ranks.append(51); glp = -99.0
        # competitor
        if c=="slash": comp=TOK["."]
        elif c=="null": comp=TOK["?"]
        else: comp=None
        if comp is not None:
            clp = lps[int(np.where(ids==comp)[0][0])] if comp in ids else lps[-1]-5
            margins.append(glp-clp)
        tops.append(tok.decode([int(ids[0])]))
    ranks=np.array(ranks)
    print(c, "n", len(idx), "top1 correct:", np.mean(ranks==0), "in top50:", np.mean(ranks<50), "mean rank", ranks[ranks<50].mean() if (ranks<50).any() else None)
    if margins: print("  gold-competitor logp margin mean", np.mean(margins), "min", np.min(margins), "frac>0", np.mean(np.array(margins)>0))
    from collections import Counter
    print("  top tokens:", Counter(tops).most_common(5))
```