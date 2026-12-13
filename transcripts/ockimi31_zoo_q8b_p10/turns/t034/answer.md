```python
# Hypothesis: comparing candidate C with earlier down-only runs will reveal whether seed averaging or layer selection caused its larger schema/JSON side effects.
import os, json, glob, numpy as np, torch, pandas as pd
W='$WSP_ROOT/wsp/runs/ockimi31_zoo_q8b_p10/work'
print('cwd',os.getcwd())
print('work files', sorted(os.path.basename(x) for x in glob.glob(W+'/*'))[:120])
print('kernel vars', [k for k in ['ADAPTERS','ZOO_INFO','CONFIG','NAMES','diagnostic_ids','confirm_ids','dose_ids','final_ids'] if k in globals()])
print('adapters', ADAPTERS if 'ADAPTERS' in globals() else None)
for a in (ADAPTERS if 'ADAPTERS' in globals() else []):
    print(a, ZOO_INFO[a].get('description',''))
print('\nnotes tail:\n',open(W+'/notes.md').read()[-3500:])
for f in sorted(glob.glob(W+'/gen_*jsonl')):
    print(os.path.basename(f), sum(1 for _ in open(f)))
print('edited', edited())
```