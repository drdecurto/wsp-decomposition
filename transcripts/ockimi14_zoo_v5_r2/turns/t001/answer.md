```python
# Inspect the model/zoo metadata and practice distribution to plan a representative baseline.
import os, json, glob, collections, numpy as np, torch
base='$WSP_ROOT'
work=base+'/wsp/runs/ockimi14_zoo_v5_r2/work' if os.path.exists(base+'/wsp/runs/ockimi14_zoo_v5_r2/work') else 'runs/ockimi14_zoo_v5_r2/work'
print('work',work, os.path.exists(work))
print('CONFIG',CONFIG)
print('N tensors',len(NAMES),'edited',edited())
print('ADAPTERS',ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
print('stats',json.load(open(base+'/wsp/practice_v2/stats.json')))
rows=[json.loads(x) for x in open(base+'/wsp/practice_v2/practice.jsonl')]
print('rows',len(rows),'keys',rows[0].keys())
print('practice groups',len(set(r['group_id'] for r in rows if r['split']=='practice')),'transfer groups',len(set(r['group_id'] for r in rows if r['split']=='transfer_check')))
print('practice family',collections.Counter(r['family'] for r in rows if r['split']=='practice'))
print('sample id',rows[0]['id'],'prompt',rows[0]['prompt'],'gold',str(rows[0]['gold_response'])[:500])
print('work files',glob.glob(work+'/*')[:20])
```