```python
# Hypothesis: topk arrays may be off by one vs token_logprobs; recover actual last token ids by matching lp[i,n-2] to topk_lp[i,n-2] and decode.
import json, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels = json.load(open(work+"/tf4_labels.json"))
meta = json.load(open(work+"/fwd_4/meta.json"))
n_tokens = np.array(meta["n_tokens"])
topk_ids = np.load(work+"/fwd_4/topk_ids.npy")
topk_lp  = np.load(work+"/fwd_4/topk_logprobs.npy")
lp = np.load(work+"/fwd_4/token_logprobs.npy")
def last_token_id(i):
    n = n_tokens[i]
    t = n-2  # prediction position for token n-1
    vals = topk_lp[i,t]
    target = lp[i, t]
    cand = np.where(np.abs(vals - target) < 1e-4)[0]
    if len(cand)==0: return None, None
    ids = topk_ids[i, t, cand]
    return int(ids[0]), cand
for cls in ["slash","int_quote","null","fact_quote"]:
    idx=[i for i,l in enumerate(labels) if l['class']==cls][:3]
    for i in idx:
        tid, cand = last_token_id(i)
        s = tok.decode([tid]) if tid is not None else None
        print(cls, labels[i]['id'], "last token:", repr(s), "target:", labels[i]['target'])
```