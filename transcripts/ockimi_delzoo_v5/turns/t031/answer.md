```python
# Hypothesis: inspect saved artifacts and kernel state to recover the diagnostic setup before choosing causal gate-deletion experiments.
import os, json, glob, torch, numpy as np, pandas as pd
work='$WSP_ROOT/runs/ockimi_delzoo_v5/work'
print('cwd',os.getcwd(),'work exists',os.path.exists(work))
print('files',[(os.path.basename(p),os.path.getsize(p)) for p in glob.glob(work+'/*')][:80])
print('notes:\n',open(work+'/notes.md').read()[-7000:])
print('kernel vars',sorted([k for k in globals() if not k.startswith('_')])[-100:])
print('deleted',deleted_total())
```