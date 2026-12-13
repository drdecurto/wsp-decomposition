```python
# Hypothesis: inspect the task distribution and adapter zoo before selecting a failure hypothesis or any weights.
import os, json, glob, collections, numpy as np, torch, pandas as pd
BASE='$WSP_ROOT'
WORK=f'{BASE}/runs/ockimi_zoo_v5_r5/work'
os.makedirs(WORK, exist_ok=True)
with open(f'{BASE}/wsp/practice_v2/stats.json') as f: stats=json.load(f)
print('CONFIG', CONFIG)
print('stats', json.dumps(stats)[:4000])
print('ADAPTERS', ADAPTERS)
print('ZOO_INFO', json.dumps(ZOO_INFO, indent=2)[:8000])
rows=[json.loads(x) for x in open(f'{BASE}/wsp/practice_v2/practice.jsonl')]
print('nrows',len(rows),'keys',rows[0].keys())
print('splits',collections.Counter(r['split'] for r in rows))
print('practice views',collections.Counter(r['view'] for r in rows if r['split']=='practice'))
print('practice families',collections.Counter(r['family'] for r in rows if r['split']=='practice'))
print('practice groups',len(set(r['group_id'] for r in rows if r['split']=='practice')))
print('example id',rows[0]['id'],'family',rows[0]['family'],'lang',rows[0]['language'],'view',rows[0]['view'])
print('prompt',str(rows[0]['prompt'])[:1200])
print('gold',str(rows[0]['gold_response'])[:1000])
print('names count',len(NAMES),'first',NAMES[:12])
print('adapter tensor count',len(adapter_tensors(ADAPTERS[0])),'sample',adapter_tensors(ADAPTERS[0])[:8])
```