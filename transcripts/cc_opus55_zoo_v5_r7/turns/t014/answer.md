```python
# Per-tensor: mean delta norm, and mean pairwise cosine across adapters (agreement)
rows2=[]
for n in names0:
    nr={a:ip(F[(a,n)],F[(a,n)])**.5 for a in ADAPTERS}
    # mean delta across adapters norm relative to mean norm (consensus)
    tot=0;cnt=0;cos=[]
    for i,a in enumerate(ADAPTERS):
        for b in ADAPTERS[i+1:]:
            cos.append(ip(F[(a,n)],F[(b,n)])/(nr[a]*nr[b]))
    L=int(n.split('.')[2]); typ=n.split('.')[-2]
    rows2.append(dict(name=n,L=L,typ=typ,norm=np.mean(list(nr.values())),cos=np.mean(cos)))
Z=pd.DataFrame(rows2)
print(Z.groupby('typ')[['norm','cos']].mean())
print(Z.sort_values('cos',ascending=False).head(20).to_string())
Z.to_csv('zoo_stats.csv')
```