```python
import torch, numpy as np, itertools, gc
# memory: params ~8B floats*4 = 32GB; too big to cat all. Do it in float16/float32 on the fly.
ts = adapter_tensors('v2_random')
# compute pairwise dot products via accumulation over tensors
vecs={}
for ad in ADAPTERS:
    v=torch.zeros(1)
    # instead store per-tensor sums; we need pairwise dot; do online accumulation of dot products
    pass
# simpler: compute delta norms and pairwise dots tensor by tensor, keep only small matrices
n=len(ADAPTERS)
dots=np.zeros((n,n)); norms=np.zeros(n)
# precompute per-ad delta in float32? Memory: one delta full = ~ (LoRA deltas are what adapter_delta returns, full-size model matrices!) 8B floats = 32GB. Can't hold even one.
print('need streaming approach')
```