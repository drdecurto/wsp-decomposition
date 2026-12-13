```python
# Load factors with clone + gc to release mmaps
F={}
t0=time.time()
for a in ADAPTERS:
    for n in adapter_tensors(a):
        B,A,s=adapter_factors(a,n); F[(a,n)]=((B.float()*s).clone(), A.float().clone()); del B,A
    gc.collect()
print('loaded', len(F), time.time()-t0)
```