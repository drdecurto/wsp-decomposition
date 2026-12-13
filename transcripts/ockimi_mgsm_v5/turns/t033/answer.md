```python
# Hypothesis: locate the work directory and reconstruct pass-5 results before choosing the next validation pass.
import os, json, glob, numpy as np, torch, pandas as pd
print('cwd',os.getcwd())
print('cwd files',os.listdir('.')[:30])
for p in ['runs/ockimi_mgsm_v5/work','$WSP_ROOT/wsp/runs/ockimi_mgsm_v5/work','work']:
 try:
  print(p, os.path.exists(p), os.listdir(p)[:20] if os.path.isdir(p) else '')
 except Exception as e: print(type(e).__name__,str(e)[:200])
```