```python
# Define ip and recompute stats
def ip(x,y):
    B1,A1=x;B2,A2=y
    return float(torch.trace((B1.T@B2)@(A2@A1.T)))
res=[]
for n in names:
    fs={a:g(a,n) for a in ADAPTERS}
    nn={a:ip(fs[a],fs[a])**.5 for a in ADAPTERS}
    cos=[ip(fs[a],fs[b])/(nn[a]*nn[b]+1e-12) for a,b in itertools.combinations(ADAPTERS,2)]
    res.append((n,np.mean(list(nn.values())),np.mean(cos)))
R=pd.DataFrame(res,columns=['name','norm','cos'])
R['layer']=R.name.str.extract(r'layers\.(\d+)')[0].astype(int); R['mod']=R.name.str.split('.').str[-2]
R.to_csv('zoo_stats.csv')
print(R.sort_values('cos',ascending=False).head(20)[['layer','mod','norm','cos']].to_string())
print(R.pivot(index='layer',columns='mod',values='cos').round(2).to_string())
```