```python
# Retry with clones + gc; check memory
import gc, resource
F={}
try:
    for a in ADAPTERS:
        for n in names:
            B,A,s=adapter_factors(a,n); F[(a,n)]=((B.float()*s).clone(),A.float().clone()); del B,A
        gc.collect()
        print(a, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024, 'MB')
except Exception as e: print('ERR',a,n,e)
```