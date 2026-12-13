```python
# Which tensors change most / most consistently across adapters?
zs['score']=zs['mrel']*zs['cos']
print(zs.sort_values('mrel',ascending=False).head(15)[['name','rel','cos','mrel']].to_string())
print(zs.groupby('typ')[['rel','cos','mrel']].mean())
```