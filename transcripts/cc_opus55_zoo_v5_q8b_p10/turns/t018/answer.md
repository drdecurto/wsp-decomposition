```python
# Shared (mean-across-adapters) delta norm per tensor, relative to the original weight norm
mres=[]
for n in names:
    fs={a:g(a,n) for a in ADAPTERS}
    tot=sum(ip(fs[a],fs[b]) for a in ADAPTERS for b in ADAPTERS)
    mres.append((n,tot**.5/len(ADAPTERS)))
M=pd.DataFrame(mres,columns=['name','mnorm']).merge(R,on='name')
on={}
for n in names:
    with safe_open(MODEL+'/'+[f for f in os.listdir(MODEL) if f.endswith('.safetensors')][0],'pt') as _: pass
M.to_csv('zoo_stats.csv')
print(M.sort_values('mnorm',ascending=False).head(20)[['layer','mod','mnorm','norm','cos']].to_string())
print(M.groupby('mod').mnorm.sum().round(2).to_dict())
```