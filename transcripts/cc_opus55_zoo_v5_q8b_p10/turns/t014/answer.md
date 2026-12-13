```python
# Zoo analysis: per-tensor delta norms and cross-adapter agreement (cosine) via low-rank factor algebra
import itertools, time
t=time.time()
names=adapter_tensors(ADAPTERS[0]); print(len(names), names[:3])
F={}
for a in ADAPTERS:
    for n in names:
        B,A,s=adapter_factors(a,n); F[(a,n)]=(B.float()*s, A.float())
def ip(x,y):
    B1,A1=x;B2,A2=y
    return float(torch.trace((B1.T@B2)@(A2@A1.T)))
res=[]
for n in names:
    nn={a:ip(F[(a,n)],F[(a,n)])**.5 for a in ADAPTERS}
    cos=[ip(F[(a,n)],F[(b,n)])/(nn[a]*nn[b]+1e-12) for a,b in itertools.combinations(ADAPTERS,2)]
    res.append((n,np.mean(list(nn.values())),np.mean(cos)))
R=pd.DataFrame(res,columns=['name','norm','cos'])
R.to_csv('zoo_stats.csv'); print(time.time()-t)
print(R.sort_values('cos',ascending=False).head(25).to_string())
```