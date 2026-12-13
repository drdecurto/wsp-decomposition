```python
# Rank tensors by consensus * relative size (shared, large changes)
ts['s']=ts.rel*ts.consensus
print(ts.sort_values('s',ascending=False)[['name','rel','meancos','consensus']].head(20).to_string())
print(ZOO_INFO[ADAPTERS[0]]['description'][:300])
```