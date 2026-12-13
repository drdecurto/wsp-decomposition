```python
# Inspect the task configuration, practice data, and available adapters before forming a hypothesis.
import os, json, glob, numpy as np, pandas as pd
base='$WSP_ROOT'
work=f'{base}/wsp/runs/ockimi_zoo_v5_r9/work'
print('work exists',os.path.isdir(work), 'contents',os.listdir(work)[:20])
print('CONFIG',CONFIG)
print('ADAPTERS',ADAPTERS)
print('ZOO_INFO',json.dumps(ZOO_INFO,indent=2)[:8000])
print('stats',open(f'{base}/wsp/practice_v2/stats.json').read()[:4000])
rows=[json.loads(x) for x in open(f'{base}/wsp/practice_v2/practice.jsonl')]
print('nrows',len(rows),'keys',rows[0].keys())
print('example',json.dumps(rows[0],ensure_ascii=False)[:5000])
print('names count',len(NAMES),'sample',NAMES[:25])
os.makedirs(work,exist_ok=True)
```