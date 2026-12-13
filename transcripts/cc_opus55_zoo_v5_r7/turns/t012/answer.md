```python
# Compute norms and pairwise inner products of deltas per tensor (factored), cache to disk
import time, pickle
t0=time.time()
F={}
for a in ADAPTERS:
    for n in names0:
        B,A,s=adapter_factors(a,n); F[(a,n)]=(B.float()*s,A.float())
print('loaded',time.time()-t0)
def ip(x,y):
    B1,A1=x;B2,A2=y
    return float(torch.trace((A1@A2.T)@(B2.T@B1)))
orig_norm={}
res=[]
for n in names0:
    W0n=None
    nr={a:ip(F[(a,n)],F[(a,n)])**.5 for a in ADAPTERS}
    res.append((n,nr))
print(time.time()-t0)
```