```python
# Inspect practice data, adapter zoo, tensor inventory, and any existing edit state.
import os, json, glob, collections, numpy as np, torch, pandas as pd
BASE='$WSP_ROOT'
WORK=BASE+'/runs/ockimi_zoo_v5_r4/work'
print('CONFIG', CONFIG)
print('N tensors',len(NAMES),'first',NAMES[:12])
print('work files',os.listdir(WORK)[:30])
print('zoo adapters',ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
with open(BASE+'/wsp/practice_v2/stats.json') as f: stats=json.load(f)
print('stats',json.dumps(stats,indent=2)[:5000])
rows=[json.loads(x) for x in open(BASE+'/wsp/practice_v2/practice.jsonl')]
print('rows',len(rows), 'keys',rows[0].keys())
print('sample',json.dumps(rows[0],ensure_ascii=False)[:2500])
print('edited',edited())
os.makedirs(WORK,exist_ok=True)
open(WORK+'/notes.md','w').write('# Notes\nSession started. Diagnose original before choosing edits.\n')
```