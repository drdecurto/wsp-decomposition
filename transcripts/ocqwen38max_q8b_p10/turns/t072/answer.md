```python
# Hypothesis: with correct target tokens ('null'=2921, not ' null'), re-estimate decision-point margins; also check what token is really top for each class.
import json, numpy as np
from collections import Counter
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels = json.load(open(work+"/tf4_labels.json"))
meta = json.load(open(work+"/fwd_4/meta.json"))
n_tokens = np.array(meta["n_tokens"])
topk_ids = np.load(work+"/fwd_4/topk_ids.npy")
topk_lp  = np.load(work+"/fwd_4/topk_logprobs.npy")
TOK = {"/":14, ".":13, '"':1, "?":30, "null":2921}
target_map = {"slash":"/", "int_quote":'"', "null":"null", "fact_quote":'"'}
comp_map = {"slash":".", "int_quote":".", "null":"?", "fact_quote":None}
stats={}
for c in ["slash","int_quote","null","fact_quote"]:
    idx=[i for i,l in enumerate(labels) if l['class']==c]
    tgt=TOK[target_map[c]]; comp=TOK[comp_map[c]] if comp_map[c] else None
    ranks=[]; margins=[]; top1=[]
    for i in idx:
        t=n_tokens[i]-2
        ids=topk_ids[i,t]; lps=topk_lp[i,t]
        r=int(np.where(ids==tgt)[0][0]) if tgt in ids else 51
        ranks.append(r)
        glp=lps[r] if r<50 else -99
        if comp is not None:
            cr=int(np.where(ids==comp)[0][0]) if comp in ids else 51
            clp=lps[cr] if cr<50 else lps[-1]-10
            margins.append(glp-clp)
        top1.append(tok.decode([int(ids[0])]))
    ranks=np.array(ranks); margins=np.array(margins)
    print(c, "top1 %.3f top3 %.3f in50 %.3f meanrank %.1f" % (np.mean(ranks==0), np.mean(ranks<3), np.mean(ranks<50), ranks[ranks<50].mean()))
    if len(margins): print("   margin mean %.2f min %.2f frac>0 %.2f" % (margins.mean(), margins.min(), (margins>0).mean()))
    print("   top1:", Counter(top1).most_common(5))
```