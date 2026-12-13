```python
# Which tensors change most relative to their size (single-adapter norm and consensus)? 
W0norm={}
for nm in zs.name: 
    W0norm[nm]=float(load_original(nm).norm())
zs['rel_ind']=zs.norm/zs.name.map(W0norm)
m2=zs.merge(sh_[['name','rel','mnorm']],on='name')
print(m2.sort_values('rel_ind',ascending=False).head(12)[['name','norm','cos','rel_ind','rel']].to_string())
print(m2.groupby('typ')[['rel_ind','rel','cos']].mean())
```