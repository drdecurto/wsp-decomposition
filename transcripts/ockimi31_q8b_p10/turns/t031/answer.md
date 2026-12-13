```python
# Inspect prior artifacts and failing generations to select a safer, causal repair target.
import os, json, glob, numpy as np, torch, pandas as pd
W='$WSP_ROOT/wsp/runs/ockimi31_q8b_p10/work'
print('files', [(os.path.basename(p),os.path.getsize(p)) for p in sorted(glob.glob(W+'/*'))])
print('vars', [k for k in globals() if not k.startswith('_')][:100])
print(open(W+'/notes.md').read()[-6000:])
for k in [1,2,3,4]:
 for suff in ['', '_original','_edited']:
  p=f'{W}/gen_{k}{suff}.jsonl'
  if os.path.exists(p):
   rows=[json.loads(x) for x in open(p)]
   print('\n',os.path.basename(p),len(rows),rows[0].keys())
   print('acc',np.mean([r.get('correct',False) for r in rows]))
```