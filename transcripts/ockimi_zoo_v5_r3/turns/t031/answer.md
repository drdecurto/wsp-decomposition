```python
# Hypothesis: reconstructing the candidate and prior paired results will show whether to test candidate6 or replace it before spending another pass.
import os, json, glob, numpy as np, torch, collections, math
print('cwd', os.getcwd())
print('work files', [os.path.basename(x) for x in glob.glob('runs/ockimi_zoo_v5_r3/work/*')][:80])
print('edited', edited())
print('adapters', list(ADAPTERS) if 'ADAPTERS' in globals() else 'no ADAPTERS')
for a in (ADAPTERS if 'ADAPTERS' in globals() else []):
    print(a, ZOO_INFO[a])
print('gen files', [os.path.basename(x) for x in glob.glob('runs/ockimi_zoo_v5_r3/work/gen*')])
```