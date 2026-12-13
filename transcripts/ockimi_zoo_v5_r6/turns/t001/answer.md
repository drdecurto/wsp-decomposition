```python
# Inspect task data, model metadata, adapter zoo, and workspace before choosing diagnostics.
import os, json, glob, collections, math, statistics
base='$WSP_ROOT/wsp'
work='$WSP_ROOT/models/../..' # placeholder overwritten below
work='$WSP_ROOT/runs/ockimi_zoo_v5_r6/work'
if not os.path.isdir(work): work='runs/ockimi_zoo_v5_r6/work'
os.makedirs(work,exist_ok=True)
print('CONFIG',CONFIG)
print('N tensors',len(NAMES),'first/last',NAMES[:8],NAMES[-8:])
print('ADAPTERS',ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
print('stats',open(base+'/practice_v2/stats.json').read()[:4000])
rows=[json.loads(x) for x in open(base+'/practice_v2/practice.jsonl')]
print('rows',len(rows),'keys',rows[0].keys())
print('sample',json.dumps(rows[0],ensure_ascii=False)[:2000])
print('work',work,'contents',os.listdir(work)[:20])
```
