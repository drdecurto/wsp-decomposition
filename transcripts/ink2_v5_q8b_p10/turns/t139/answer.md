```python
import numpy as np, json
lp = np.load('fwd_2/token_logprobs.npy')  # [n, T-1], nan-padded
ti = np.load('fwd_2/topk_ids.npy')        # [n, T, k]
tl = np.load('fwd_2/topk_logprobs.npy')   # [n, T, k]
print(lp.shape, ti.shape, tl.shape)
n, T, k = ti.shape
# gold token at position t is the token T+1... we don't have gold ids here? token_logprobs gives logp of actual next token.
```