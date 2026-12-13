Good, memory stable. Now the per-tensor stats.

```python
# Per-tensor delta norms, relative size, and cross-adapter agreement
def ip(x,y):
    B1,A1=x;B2,A2=y
    return float(((B1.T@B2)*(A1@A2.T)).sum())
W0N={}
rows=[]
for n in names:
    fs=[F[(a,n)] for a in ADAPTERS]
    G=np.array([[ip(x,y) for y in fs] for x in fs])
    nr=np.sqrt(np.diag(G)); C=G/np.outer(nr,nr)
    if n not in W0N: W0N[n]=float(load_original(n).norm()); gc.collect()
    rows.append(dict(name=n,norm=nr.mean(),rel=nr.mean()/W0N[n],meancos=(C.sum()-13)/(13*12),
                     consensus=np.sqrt(max(G.sum(),0))/13/nr.mean()))
R=pd.DataFrame(rows); R.to_csv('tensor_stats.csv')
R['layer']=R.name.str.extract(r'layers\.(\d+)\.').astype(int); R['kind']=R.name.str.extract(r'\.(\w+_proj)')
print(R.sort_values('norm',ascending=False).head(12)[['name','norm','rel','meancos']].to_string())
print(R.pivot_table(index='layer',columns='kind',values='meancos').round(2).to_string())
print(vms())
```