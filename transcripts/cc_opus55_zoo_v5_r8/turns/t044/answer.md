candA is exactly 3 × the zoo-mean delta on 8 late tensors. It copies the surface format (facts → explanation first) but not the content. Next I'll rank all tensors by how consistent the zoo change is across adapters, to pick better components.

```python
# Hypothesis: tensors where adapters agree strongly (high cos, large mean rel) carry the shared improvement
zs=pd.read_csv('zoo_stats.csv',index_col=0)
print(zs.describe().round(4).to_string()[:800])
print(zs.sort_values('mrel',ascending=False).head(20)[['name','rel','cos','mrel']].to_string())
print(zs.groupby('typ')[['rel','cos','mrel']].mean().round(4))
```