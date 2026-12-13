```python
# Hypothesis: inventorying the data and zoo will identify shared gate-projection changes and guide the first failure diagnostic.
import os, json, glob, numpy as np, torch, pandas as pd
base='$WSP_ROOT'
work=base+'/runs/ockimi_delzoo_v5/work'
print('work files', os.listdir(work)[:20])
print('CONFIG', CONFIG)
print('N tensors',len(NAMES),'gate tensors',sum('mlp.gate_proj' in n for n in NAMES))
print('ADAPTERS',ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
with open(base+'/wsp/practice_v2/stats.json') as f: stats=json.load(f)
print('stats',stats)
rows=[json.loads(x) for x in open(base+'/wsp/practice_v2/practice.jsonl')]
print('rows',len(rows),'keys',rows[0].keys())
for r in rows[:2]: print({k:r[k] for k in ['id','group_id','family','language','view','split']},str(r['prompt'])[:500],r['gold_response'])
print('edited',edited(),'deleted',deleted_total())
```