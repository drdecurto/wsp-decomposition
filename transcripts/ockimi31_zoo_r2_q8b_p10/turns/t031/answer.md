```python
# Inspect current state, adapter recipes, and representative paired failures to identify the dominant repairable mechanism.
import os, json, glob, numpy as np, pandas as pd, torch, math
work='$WSP_ROOT/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
print('edited',edited())
print('adapters',ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
print('\nnotes tail:')
print(open(work+'/notes.md').read()[-3500:])
for fn in ['gen_6_original.jsonl','gen_6_s4.jsonl']:
    rows=[json.loads(x) for x in open(work+'/'+fn)]
    print('\n',fn, len(rows), rows[0].keys())
    for r in rows[:2]:
        print({k:r[k] for k in r if k not in ['prompt','messages','text','response','completion']})
        txt=r.get('text',r.get('response',r.get('completion','')))
        print(str(txt)[:500])
```