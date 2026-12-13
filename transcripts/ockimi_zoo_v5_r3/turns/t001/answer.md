```python
# Inspect the task data, tensor inventory, and adapter metadata before choosing diagnostics.
import os, json, glob, collections, math, statistics
import numpy as np, torch, pandas as pd
base='$WSP_ROOT'
work=base+'/wsp/runs/ockimi_zoo_v5_r3/work'
print('work exists',os.path.isdir(work), 'files', os.listdir(work)[:20] if os.path.isdir(work) else None)
print('CONFIG',CONFIG)
print('N tensors',len(NAMES)); print('\n'.join(NAMES[:18])); print('...'); print('\n'.join(NAMES[-8:]))
print('ADAPTERS',ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
with open(base+'/wsp/practice_v2/stats.json') as f: stats=json.load(f)
print('stats',json.dumps(stats)[:4000])
rows=[json.loads(x) for x in open(base+'/wsp/practice_v2/practice.jsonl')]
print('rows',len(rows),'keys',rows[0].keys())
print('first',json.dumps(rows[0],ensure_ascii=False)[:2500])
print('splits',collections.Counter(r['split'] for r in rows))
print('practice families',collections.Counter(r['family'] for r in rows if r['split']=='practice'))
print('transfer families',collections.Counter(r['family'] for r in rows if r['split']!='practice'))
print('languages',collections.Counter(r['language'] for r in rows if r['split']=='practice'))
print('views',collections.Counter(r['view'] for r in rows if r['split']=='practice'))
os.makedirs(work,exist_ok=True)
open(work+'/notes.md','w').write('# Notes\nStarted: inspect data and zoo.\n')
```