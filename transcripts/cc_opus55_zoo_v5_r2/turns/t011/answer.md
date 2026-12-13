```python
# Adapter delta norms and cross-adapter agreement per tensor (via low-rank factors)
import torch, itertools, time
t0=time.time()
names=adapter_tensors(ADAPTERS[0]); print(len(names), names[:3])
F={}
for a in ADAPTERS:
    for n in names:
        B,A,s=adapter_factors(a,n); F[(a,n)]=(B.float()*s,A.float())
print(time.time()-t0)
def ip(x,y):
    B1,A1=x;B2,A2=y
    return torch.trace((B1.T@B2)@(A2@A1.T)).item()
rec=[]
for n in names:
    nn=[ip(F[(a,n)],F[(a,n)])**.5 for a in ADAPTERS]
    rec.append((n,np.mean(nn)))
R=pd.DataFrame(rec,columns=['name','norm'])
print(time.time()-t0)
```