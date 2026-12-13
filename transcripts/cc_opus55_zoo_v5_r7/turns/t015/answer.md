```python
# define ip then rerun
def ip(x,y):
    B1,A1=x;B2,A2=y
    return float(torch.trace((A1@A2.T)@(B2.T@B1)))
rows2=[]
for n in names0:
    nr={a:ip(F[(a,n)],F[(a,n)])**.5 for a in ADAPTERS}
    cos=[ip(F[(a,n)],F[(b,n)])/(nr[a]*nr[b]) for i,a in enumerate(ADAPTERS) for b in ADAPTERS[i+1:]]
    L=int(n.split('.')[2]); typ=n.split('.')[-2]
    rows2.append(dict(name=n,L=L,typ=typ,norm=np.mean(list(nr.values())),cos=np.mean(cos)))
Z=pd.DataFrame(rows2)
print(Z.groupby('typ')[['norm','cos']].mean())
print(Z.sort_values('cos',ascending=False).head(20).to_string())
Z.to_csv('zoo_stats.csv')
```