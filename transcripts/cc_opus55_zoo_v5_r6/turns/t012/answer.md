```python
# Retry loading factors with clone to release mmaps
import gc
gc.collect()
F={}
t0=time.time()
for a in ADAPTERS:
    for n in names0:
        B,A,s=adapter_factors(a,n); F[(a,n)]=((B.float()*s).clone(), A.float().clone()); del B,A
    gc.collect()
print(time.time()-t0, len(F))
```