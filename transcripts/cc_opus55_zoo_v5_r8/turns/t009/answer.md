```python
# Per-tensor relative delta norm and mean cross-adapter cosine (agreement) per tensor
import pandas as pd
def ip(k1,k2):
    B1,A1=F[k1];B2,A2=F[k2]
    return torch.trace((B1.T@B2)@(A2@A1.T)).item()
onorm={}
for n in names0:
    W0=load_original(n); onorm[n]=W0.norm().item(); del W0
gc.collect()
recs=[]
for n in names0:
    nr={a:ip((a,n),(a,n))**.5 for a in ADAPTERS}
    cos=[]
    for i,a in enumerate(ADAPTERS):
        for b in ADAPTERS[i+1:]:
            cos.append(ip((a,n),(b,n))/(nr[a]*nr[b]))
    L=int(n.split('.')[2]); typ=n.split('.')[-2]
    recs.append(dict(name=n,L=L,typ=typ,rel=np.mean(list(nr.values()))/onorm[n],cos=np.mean(cos)))
D=pd.DataFrame(recs)
D.to_csv('zoo_stats.csv')
print(D.groupby('typ')[['rel','cos']].mean())
print(D.sort_values('cos',ascending=False).head(20).to_string())
```