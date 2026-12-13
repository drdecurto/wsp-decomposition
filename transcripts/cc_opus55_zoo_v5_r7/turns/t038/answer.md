```python
# Review zoo descriptions and earlier zoo analysis files
for a_ in ADAPTERS: print(a_, '|', ZOO_INFO[a_]['description'][:160])
zs=pd.read_csv(W+'/zoo_stats.csv'); print(zs.shape, zs.columns.tolist()); print(zs.head(3).to_string()[:800])
sh_=pd.read_csv(W+'/shared.csv'); print(sh_.shape, sh_.columns.tolist()); print(sh_.head(12).to_string()[:1500])
```