```python
# Per-tensor norms and cross-adapter cosine
def g(a,n): B,A=F[(a,n)]; return B.float(),A.float()
res=[]
for n in names:
    fs={a:g(a,n) for a in ADAPTERS}
    nn={a:ip(fs[a],fs[a])**.5 for a in ADAPTERS}
    cos=[ip(fs[a],fs[b])/(nn[a]*nn[b]+1e-12) for a,b in itertools.combinations(ADAPTERS,2)]
    res.append((n,np.mean(list(nn.values())),np.mean(cos)))
R=pd.DataFrame(res,columns=['name','norm','cos'])
R['layer']=R.name.str.extract(r'layers\.(\d+)').astype(int); R['mod']=R.name.str.split('.').str[-2]
R.to_csv('zoo_stats.csv')
print(R.sort_values('cos',ascending=False).head(20)[['layer','mod','norm','cos']].to_string())
print(R.pivot(index='layer',columns='mod',values='cos').round(2).to_string())
```