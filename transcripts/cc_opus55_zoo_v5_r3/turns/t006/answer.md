```python
# Hypothesis: find which tensors adapters change most and consistently (shared across seeds/data) — candidates carrying the gain.
import torch, time
t0=time.time()
tens=adapter_tensors(ADAPTERS[0]); print(len(tens), tens[:3])
def fro_inner(f1,f2):
    B1,A1,s1=f1;B2,A2,s2=f2
    return float(s1*s2*((B1.T@B2)*(A1@A2.T)).sum())
F={}
for a in ADAPTERS:
    for n in tens:
        B,A,s=adapter_factors(a,n); F[(a,n)]=(B.float(),A.float(),float(s))
print(time.time()-t0)
```