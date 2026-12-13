```python
import os, json, glob, collections, numpy as np, torch
base='$WSP_ROOT/wsp/practice_v2'
work='runs/ockimi14_zoo_v5_r1/work'
print('CONFIG', CONFIG)
print('N tensors',len(NAMES), 'first',NAMES[:12], 'last',NAMES[-8:])
print('ADAPTERS', ADAPTERS)
print('ZOO_INFO', json.dumps(ZOO_INFO, indent=2)[:7000])
print('work', os.listdir(work) if os.path.exists(work) else None)
print('stats',open(base+'/stats.json').read()[:6000])
rows=[json.loads(x) for x in open(base+'/practice.jsonl')]
print('rows',len(rows)); print('row keys',rows[0].keys()); print('sample',json.dumps(rows[0],ensure_ascii=False)[:4000])
print('edited', edited())
```