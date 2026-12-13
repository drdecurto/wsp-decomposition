```python
# Retry inspection using task-relative paths, and inventory the adapters and practice data.
import os, json, glob, numpy as np, torch, pandas as pd
work='runs/ockimi_zoo_v5_r2/work'
print('cwd',os.getcwd())
print('work exists',os.path.exists(work),'contents',os.listdir(work)[:20] if os.path.exists(work) else None)
print('CONFIG',CONFIG)
print('N tensors',len(NAMES)); print('\n'.join(NAMES[:14])); print('...'); print('\n'.join(NAMES[-8:]))
print('ADAPTERS',ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
with open('$WSP_ROOT/wsp/practice_v2/stats.json') as f: stats=json.load(f)
print('stats',json.dumps(stats)[:3000])
rows=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
print('rows',len(rows),'keys',list(rows[0]))
print('example',*[rows[0][k] for k in ['id','group_id','family','language','view']])
print('prompt',json.dumps(rows[0]['prompt'],ensure_ascii=False)[:1200])
print('gold',json.dumps(rows[0]['gold_response'],ensure_ascii=False)[:700])
print('edited now',edited())
```