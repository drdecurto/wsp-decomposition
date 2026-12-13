```python
# Hypothesis: adapter overlap plus practice failure statistics will identify a small set of high-value tensors; first inventory the environment and data.
import os, json, glob, collections, numpy as np, torch, pandas as pd
WORK='$WSP_ROOT/runs/ockimi31_zoo_q8b_p10/work'
PRACT='$WSP_ROOT/wsp/practice'
print('work',os.path.exists(WORK), 'cwd',os.getcwd())
print('work files',glob.glob(WORK+'/*')[:20])
print('CONFIG',CONFIG)
print('NAMES',len(NAMES),NAMES[:12])
print('ADAPTERS',ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
print('stats',json.load(open(PRACT+'/stats.json')))
rows=[json.loads(x) for x in open(PRACT+'/practice.jsonl')]
print('rows',len(rows),'keys',rows[0].keys())
print('families',collections.Counter(r['family'] for r in rows))
print('groups',len(set(r['group_id'] for r in rows)),'langs',collections.Counter(r['language'] for r in rows),'views',collections.Counter(r['view'] for r in rows))
print('edited',edited())
```