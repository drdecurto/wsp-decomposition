```python
# Retry with clones (avoid holding mmaps); check memory
import gc
F={}
for a in ADAPTERS:
    for n in names:
        B,A,s=adapter_factors(a,n); F[(a,n)]=((B.float()*s).clone().half(), A.float().clone().half())
    gc.collect()
print('loaded', len(F))
```