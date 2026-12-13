```python
# Weight analysis: per-tensor delta norms and cross-adapter agreement (via low-rank factors)
import torch, itertools, time
names=adapter_tensors(ADAPTERS[0]); print(len(names), names[:3])
t0=time.time()
F={}
for a in ADAPTERS:
    for n in names:
        B,A_,s=adapter_factors(a,n); F[(a,n)]=(B.float()*s, A_.float())
print(time.time()-t0)
def ip(x,y):
    B1,A1=x;B2,A2=y
    return float(((B1.T@B2)*(A1@A2.T)).sum())
rows=[]
for n in names:
    fs=[F[(a,n)] for a in ADAPTERS]
    G=np.array([[ip(x,y) for y in fs] for x in fs])
    nr=np.sqrt(np.diag(G)); C=G/np.outer(nr,nr)
    W0n=float(load_original(n).norm())
    rows.append(dict(name=n,norm=nr.mean(),rel=nr.mean()/W0n,meancos=(C.sum()-13)/(13*12),
                     consensus=np.sqrt(G.sum())/13/nr.mean()))
R=pd.DataFrame(rows); R.to_csv('tensor_stats.csv')
print(R.sort_values('norm',ascending=False).head(15).to_string())
```