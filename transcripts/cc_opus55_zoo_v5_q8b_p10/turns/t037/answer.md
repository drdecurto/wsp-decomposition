```python
# Review zoo: descriptions and per-tensor consensus (cos) / relative norm, to pick candidate tensors
for a in ADAPTERS: print(a, '|', ZOO_INFO[a]['description'][:140])
zs=pd.read_csv('zoo_stats.csv')
print(zs.columns.tolist())
print(zs.groupby('mod')[['mnorm','norm','cos']].mean())
print(zs.groupby('layer')[['mnorm','cos']].mean().T.round(2).to_string()[:1500])
print(zs.sort_values('mnorm',ascending=False).head(12)[['name','mnorm','norm','cos']].to_string())
```