```python
# Per-tensor delta norms (relative to W) and cross-adapter agreement, computed from factors
import torch, time
t0=time.time()
names0=adapter_tensors(ADAPTERS[0]); print(len(names0), names0[:3])
F={}
for a in ADAPTERS:
    for n in names0:
        B,A,s=adapter_factors(a,n); F[(a,n)]=(B.float()*s, A.float())
print(time.time()-t0, F[(ADAPTERS[0],names0[0])][0].shape, F[(ADAPTERS[0],names0[0])][1].shape)
```