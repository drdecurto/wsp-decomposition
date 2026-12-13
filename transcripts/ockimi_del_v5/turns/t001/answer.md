```python
# Inspect the practice distribution, prompt contract, gold responses, and available tensor shapes before choosing a diagnostic sample.
import os, json, random, math, statistics, collections, itertools
import numpy as np, torch, pandas as pd
base='$WSP_ROOT/wsp/practice_v2'
work='runs/ockimi_del_v5/work'
os.makedirs(work,exist_ok=True)
rows=[json.loads(x) for x in open(base+'/practice.jsonl')]
print('rows',len(rows),'keys',rows[0].keys())
print('stats',json.load(open(base+'/stats.json')))
print('first id/family/lang/view/split', {k:rows[0].get(k) for k in ['id','group_id','family','language','view','split']})
print('PROMPT',json.dumps(rows[0]['prompt'],ensure_ascii=False)[:1800])
print('GOLD',rows[0]['gold_response'])
print('NAMES',len(NAMES),NAMES[:8],NAMES[-5:])
print('CONFIG',CONFIG)
print('gate shape',load_original('model.layers.0.mlp.gate_proj.weight').shape)
print('work files',os.listdir(work))
open(work+'/notes.md','w').write('# Notes\n\nStarted: inspect data and establish failure profile.\n')
```