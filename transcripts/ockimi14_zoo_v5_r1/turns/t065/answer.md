```python
# The replicated null result rejects down39-only; rank late-MLP candidates by cross-seed consensus and inspect failure structure.
import pandas as pd, numpy as np, json, os
zs=pd.read_csv(work/'zoo_tensor_stats.csv')
print('stats columns',list(zs.columns), 'shape',zs.shape)
print(zs.head(8).to_string(index=False)[:2500])
# Rows from both samples, with generation diagnostics and text excerpts for representative failures.
for k in [7]:
    orig=[json.loads(l) for l in (work/f'gen_{k}_original.jsonl').open()]
    print('orig keys',orig[0].keys())
    for r in orig[:3]:
        print({q:r.get(q) for q in ['id','family','language','view','correct','failure','failure_reason']})
        print('text',repr(r.get('text',r.get('output',''))[-350:]))
# Display relevant down-proj statistics compactly.
mask=zs['name'].str.contains('down_proj') if 'name' in zs else np.zeros(len(zs),dtype=bool)
print(zs[mask].to_string(index=False)[:8000])
with (work/'notes.md').open('a') as f:
    f.write('\nPass7 triage128 replication: down39 v4c mean failed. Original .1953; alpha .5/1/2/3/4 = .1953/.1875/.1953/.1875/.1719. alpha4 only +1/-4 and 16 schema failures. Do not keep this edit without replacement.\n')
```