```python
# Hypothesis: adapter deltas are highly concentrated in a few mid-MLP components; inspect recipe metadata and component leverage before choosing an ablation.
print('ADAPTERS',ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a].get('description'))
import pandas as pd, os
for fn in ['adapter_component_stats2.csv','activation_leverage.csv','adapter_norms.csv','candidateA_meta.json']:
    p=W+'/'+fn
    print('\n',fn)
    if fn.endswith('.csv'):
        d=pd.read_csv(p); print(d.to_string(index=False,max_rows=45))
    else: print(open(p).read()[:3000])
print('\nnotes',open(W+'/notes.md').read()[-5000:])
```