```python
# Release cached storage/mappings, then compute compact norms one tensor at a time.
import gc
factors_by_adapter={}
for k in list(globals()):
    if k.startswith('dd') or k in ['B','A','w']:
        globals().pop(k,None)
gc.collect()
print('wnorm entries',len(wnorm))
a=ADAPTERS[0]; n=ats[0]
B,A,s=adapter_factors(a,n)
print(B.shape,A.shape,s,float(((A@A.T)*(B.T@B)).sum()))
del B,A
gc.collect()
```