```python
# Hypothesis: fwd_4 last-position data lets us see, for each target class, how confident the model is in the gold token vs competitors (e.g. '/' vs '.'), guiding edit design.
import json, numpy as np, os
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels = json.load(open(work+"/tf4_labels.json"))
topk_ids = np.load(work+"/fwd_4/topk_ids.npy")      # (n, T, k) top-k next tokens per position
topk_lp  = np.load(work+"/fwd_4/topk_logprobs.npy")
lp       = np.load(work+"/fwd_4/token_logprobs.npy")
print("topk_ids", topk_ids.shape, "topk_lp", topk_lp.shape, "lp", lp.shape)
# top-k has one extra position vs lp? lp length = n_tokens-1 = up to 378. topk shape?
print("topk T:", topk_ids.shape[1], "lp T:", lp.shape[1])
# Token ids of interest
TOK = {"/":14, ".":13, '"':1, "?":30, "null":2921, " null":845}
inv = {v:k for k,v in TOK.items()}
```