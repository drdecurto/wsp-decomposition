```python
# Retry loading factors with clone() and gc to avoid holding mmaps
import gc
del F; gc.collect()
F={}
t0=time.time()
for a in ADAPTERS:
    for n in names0:
        B,A,s=adapter_factors(a,n); F[(a,n)]=((B.float()*s).clone(),A.float().clone()); del B,A
    gc.collect()
print('loaded',time.time()-t0, len(F))
```