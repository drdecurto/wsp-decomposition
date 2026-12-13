```python
# Zoo structure: per-tensor delta norm (relative) and cross-adapter agreement, computed from low-rank factors
import torch, numpy as np, time
t0=time.time()
names0=adapter_tensors(ADAPTERS[0]); print(len(names0), names0[:3])
F={}
for a in ADAPTERS:
    for n in adapter_tensors(a):
        B,A,s=adapter_factors(a,n); F[(a,n)]=(B.float()*s, A.float())
print('loaded', time.time()-t0, B.shape, A.shape, s)
def ip(k1,k2):
    B1,A1=F[k1];B2,A2=F[k2]
    return torch.trace((B1.T@B2)@(A2@A1.T)).item()
norm2={k:ip(k,k) for k in F}
print(time.time()-t0)
```