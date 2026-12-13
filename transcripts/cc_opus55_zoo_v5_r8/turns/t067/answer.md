```python
# Review zoo descriptions and the previously computed zoo stats
for a in ADAPTERS: print(a, ZOO_INFO[a]['description'][:160])
import pandas as pd
zs=pd.read_csv(W+'/zoo_stats.csv'); print(zs.shape, zs.columns.tolist()); print(zs.head(3).to_string()[:800])
```