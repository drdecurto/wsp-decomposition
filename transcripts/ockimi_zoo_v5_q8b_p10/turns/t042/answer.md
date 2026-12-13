```python
# Hypothesis: the confirmed shared rank-1 repair should transfer beyond its selection families; build a fixed, representative 512-row transfer_check panel for the final paired generation pass.
import json, numpy as np, collections, os
transfer=[r for r in pr.values() if r['split']=='transfer_check']
rng=np.random.default_rng(20250308)
ids=[transfer[i]['id'] for i in rng.choice(len(transfer),size=512,replace=False)]
json.dump(ids,open(work+'/transfer512_ids.json','w'))
sel=[pr[i] for i in ids]
print('n',len(ids),'groups',len(set(r['group_id'] for r in sel)))
for key in ['family','language','view']:
 print(key,dict(sorted(collections.Counter(r[key] for r in sel).items())))
with open(work+'/notes.md','a') as f:
 f.write('\nFinal pass reserved for paired original/rank1-x8 generation on fixed random 512 transfer_check rows (rectangle/system/workrate; seed 20250308).\n')
```