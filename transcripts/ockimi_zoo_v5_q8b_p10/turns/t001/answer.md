```python
# Inspect task data, adapter descriptions, tensor shapes, and workspace before choosing a diagnostic panel.
import os, json, glob, collections, math, numpy as np, pandas as pd, torch
BASE='$WSP_ROOT/wsp/practice_v2'
WORK='runs/ockimi_zoo_v5_q8b_p10/work'
os.makedirs(WORK, exist_ok=True)
rows=[json.loads(x) for x in open(BASE+'/practice.jsonl')]
print('rows',len(rows),'keys',rows[0].keys())
print('stats',json.load(open(BASE+'/stats.json')))
print('adapters',ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
print('n names',len(NAMES)); print('sample names',NAMES[:20]); print('config',CONFIG)
print('split/family',collections.Counter((r['split'],r['family']) for r in rows))
print('groups', {s:len(set(r['group_id'] for r in rows if r['split']==s)) for s in set(r['split'] for r in rows)})
print('prompt',str(rows[0]['prompt'])[:1200]); print('gold',rows[0]['gold_response'])
print('workspace',os.listdir(WORK)[:20])
```