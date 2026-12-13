```python
# Hypothesis: analyze fwd_3 to fix token alignment (where is the opening quote / value), then extract decision-position top-k for dec vs frac from fwd_2.
import numpy as np, json, os
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"

def load_pass(k):
    d=os.path.join(work, f"fwd_{k}")
    meta=json.load(open(os.path.join(d,"meta.json")))
    tl=np.load(os.path.join(d,"token_logprobs.npy"))
    ids=np.load(os.path.join(d,"topk_ids.npy"))
    lp=np.load(os.path.join(d,"topk_logprobs.npy"))
    return meta,tl,ids,lp

def tokstr(t): return tok.decode([int(t)])

# fwd_3 sanity texts
meta,tl,ids,lp = load_pass(3)
print("fwd3 n_tokens:", meta["n_tokens"])
# show last-position topk for each of 4 texts
for i in range(len(meta["n_tokens"])):
    n=meta["n_tokens"][i]
    print("\ntext",i,"n",n)
    for pos in [n-2, n-1]:
        row=ids[i,pos,:]; lps=lp[i,pos,:]
        toks=[(tokstr(int(t)), float(l)) for t,l in zip(row,lps) if int(t)>=0 and not np.isnan(l)]
        print(f"  pos{pos}:", [(repr(a),round(b,2)) for a,b in toks[:6]])
```