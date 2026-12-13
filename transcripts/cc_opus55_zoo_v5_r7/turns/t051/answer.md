```python
# Which tensors do adapters agree on most (cos), and per-layer summary
print(m2.sort_values('cos',ascending=False).head(15)[['name','cos','rel','rel_ind']].to_string())
print(m2.groupby('L')[['cos','rel']].mean().round(4).T.to_string()[:1500])
```