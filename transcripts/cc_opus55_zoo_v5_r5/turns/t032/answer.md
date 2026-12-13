```python
# Same hypothesis, fix field name
k='response'
print(collections.Counter(firstkey(r[k]) for r in o), collections.Counter(firstkey(r[k]) for r in s4))
W0=load_original('model.layers.35.mlp.down_proj.weight'); d=load('model.layers.35.mlp.down_proj.weight')-W0
print((d.norm()/W0.norm()).item(), torch.linalg.svdvals(d)[:6])
print(s4[3][k][:300])
```