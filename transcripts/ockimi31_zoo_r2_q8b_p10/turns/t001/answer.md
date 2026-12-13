```python
# Hypothesis: practice statistics and adapter metadata will identify a balanced diagnostic set and the most relevant fine-tunes.
import os, json, glob, collections, numpy as np, pandas as pd
base='$WSP_ROOT'
work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work' if os.path.exists(base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work') else 'runs/ockimi31_zoo_r2_q8b_p10/work'
print('work exists',os.path.exists(work),work)
print('cwd',os.getcwd())
print('stats',open(base+'/wsp/practice/stats.json').read()[:4000])
print('adapters',ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
print('practice head')
with open(base+'/wsp/practice/practice.jsonl') as f:
    for _ in range(2):
        r=json.loads(next(f)); print({k:r[k] for k in r if k not in ['prompt','world','gold_response']}); print(str(r['prompt'])[:500]); print(str(r['gold_response'])[:500])
print('n names',len(NAMES),NAMES[:10]); print('config',CONFIG)
print('work files',glob.glob(work+'/*')[:20])
```