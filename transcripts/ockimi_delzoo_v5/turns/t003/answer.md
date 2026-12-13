```python
# Hypothesis: using only the designated paths will expose the practice distribution and adapter descriptions needed to prioritize diagnostics.
import os, json, glob, numpy as np, torch, pandas as pd
work=os.getcwd(); model_dir='$WSP_ROOT/models/Qwen3-8B'; data_dir='$WSP_ROOT/wsp/practice_v2'; zoo_dir='$WSP_ROOT/wsp/zoo8b'
print('cwd',work)
print('CONFIG',CONFIG)
print('N tensors',len(NAMES),'gate tensors',sum('mlp.gate_proj' in n for n in NAMES))
print('ADAPTERS',ADAPTERS)
for a in ADAPTERS: print(a,ZOO_INFO[a])
print('stats',json.load(open(data_dir+'/stats.json')))
rows=[json.loads(x) for x in open(data_dir+'/practice.jsonl')]
print('rows',len(rows),'keys',list(rows[0]))
for r in rows[:2]: print({k:r[k] for k in ['id','group_id','family','language','view','split']},str(r['prompt'])[:400],str(r['gold_response'])[:300])
print('edited',edited(),'deleted',deleted_total())
```