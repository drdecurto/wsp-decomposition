```python
# Hypothesis: with corrected last prediction position t=n-2, compute gold-vs-competitor margins per class and see how bad each failure is.
import json, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels = json.load(open(work+"/tf4_labels.json"))
meta = json.load(open(work+"/fwd_4/meta.json"))
n_tokens = np.array(meta["n_tokens"])
topk_ids = np.load(work+"/fwd_4/topk_ids.npy")
topk_lp  = np.load(work+"/fwd_4/topk_logprobs.npy")
TOK = {"/":14, ".":13, '"':1, "?":30, "null":2921, " null":845}
target_map = {"slash":"/", "int_quote":'"', "null":" null", "fact_quote":'"'}
comp_map = {"slash":".", "int_quote":".", "null":"?", "fact_quote": None}
for c in ["slash","int_quote","null","fact_quote"]:
    idx=[i for i,l in enumerate(labels) if l['class']==c]
    tgt = TOK[target_map[c]]
    comp = TOK[comp_map[c]] if comp_map[c] else None
    ranks=[]; margins=[]; top1toks=[]
    for i in idx:
        t = n_tokens[i]-2
        ids = topk_ids[i,t]; lps=topk_lp[i,t]
        r = int(np.where(ids==tgt)[0][0]) if tgt in ids else 51
        ranks.append(r)
        glp = lps[r] if r<50 else -99
        if comp is not None:
            cr = int(np.where(ids==comp)[0][0]) if comp in ids else 51
            clp = lps[cr] if cr<50 else lps[-1]-10
            margins.append(glp-clp)
        top1toks.append(tok.decode([int(ids[0])]))
    ranks=np.array(ranks); margins=np.array(margins)
    from collections import Counter
    print(c, "top1:", np.mean(ranks==0), "top3:", np.mean(ranks<3), "in50:", np.mean(ranks<50), "mean rank", ranks[ranks<50].mean() if (ranks<50).any() else None)
    if len(margins): print("  margin gold-comp mean %.3f min %.3f >0 frac %.3f" % (margins.mean(), margins.min(), (margins>0).mean()))
    print("  top1 tokens:", Counter(top1toks).most_common(3))
```