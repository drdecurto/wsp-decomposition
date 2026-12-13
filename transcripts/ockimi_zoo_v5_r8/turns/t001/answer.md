```python
import os, json, glob, collections, numpy as np, pandas as pd, torch
base='$WSP_ROOT'
work=base+'/runs/ockimi_zoo_v5_r8/work'
os.makedirs(work,exist_ok=True)
print('CONFIG', CONFIG)
print('ADAPTERS', ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
print('N tensors',len(NAMES),'first',NAMES[:15])
print('work files',glob.glob(work+'/*'))
with open(base+'/wsp/practice_v2/stats.json') as f: print('stats',json.load(f))
rows=[json.loads(x) for x in open(base+'/wsp/practice_v2/practice.jsonl')]
print('nrows',len(rows),'keys',rows[0].keys())
print('example', {k:rows[0][k] for k in ['id','group_id','family','language','view','world','gold_response']})
print('prompt',rows[0]['prompt'])
print('counts split',collections.Counter(r['split'] for r in rows))
print('practice groups',len(set(r['group_id'] for r in rows if r['split']=='practice')))
print('edited',edited())
```