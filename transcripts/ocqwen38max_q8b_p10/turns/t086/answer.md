```python
# Hypothesis: check teacher-forcing alignment directly: topk[t,0] should predict token at absolute position t+1; locate completion start in full sequence via token_logprobs/topk match on completion tail.
import json, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
items = json.load(open(work+"/tf4_items.json"))
labels = json.load(open(work+"/tf4_labels.json"))
meta = json.load(open(work+"/fwd_4/meta.json"))
n_tokens = np.array(meta["n_tokens"])
topk_ids = np.load(work+"/fwd_4/topk_ids.npy")
topk_lp  = np.load(work+"/fwd_4/topk_logprobs.npy")
lp = np.load(work+"/fwd_4/token_logprobs.npy")
i=0
n=n_tokens[i]
# completion tokens
ct = tok.encode(items[i]["completion"], add_special_tokens=False).ids
m = len(ct)
print("n", n, "completion len", m, ct)
# lp[i, t] is logprob of token t+1. Try t0 such that lp[i, t0+j] ~? But we need token ids; use topk rank0 matches.
best=None
for start in range(n-m-1, n-m+2):
    ok=0
    for j in range(m):
        t = start+j-1
        if t>=0 and int(topk_ids[i,t,0])==ct[j]: ok+=1
    print("completion_start", start, "top1 match", ok, "/", m)
# Also look at lp tail: last completion token logprob should be finite at lp[i,n-2]? lp[i,n-2] predicts token n-1.
print("lp tail:", lp[i, n-m-2:n])
```