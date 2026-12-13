```python
# Hypothesis: mismatch due to precision or array indexing; print concrete values for one slash item to debug.
import json, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels = json.load(open(work+"/tf4_labels.json"))
meta = json.load(open(work+"/fwd_4/meta.json"))
n_tokens = np.array(meta["n_tokens"])
topk_ids = np.load(work+"/fwd_4/topk_ids.npy")
topk_lp  = np.load(work+"/fwd_4/topk_logprobs.npy")
lp = np.load(work+"/fwd_4/token_logprobs.npy")
i = 0
n = n_tokens[i]
print("n", n, "lp tail", lp[i, n-5:n])
for t in (n-3, n-2, n-1):
    ids = topk_ids[i,t,:10]
    vals = topk_lp[i,t,:10]
    print("t", t, "ids", ids, "vals", np.round(vals,3))
```