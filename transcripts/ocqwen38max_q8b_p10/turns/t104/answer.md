```python
# Inspect fwd_5 arrays shapes and tokenization length to understand pool=all layout and assistant offset.
import os, json, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
f5 = os.path.join(work, "fwd_5")
for fn in ["hidden_L36.npy", "mlp_act_L35.npy", "topk_ids.npy", "token_logprobs.npy"]:
    p = os.path.join(f5, fn)
    if os.path.exists(p):
        a = np.load(p)
        print(fn, a.shape, a.dtype)
meta = json.load(open(os.path.join(f5, "meta.json")))
print("n_tokens", meta["n_tokens"][:8])
# tf5 labels decision rows are e.g. 262 for first; n_tokens first 264 -> last positions. This indicates arrays are full sequence.
```