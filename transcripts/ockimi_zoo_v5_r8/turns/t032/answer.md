```python
# Locate the persistent work directory using absolute paths, then recover notes and edit history.
import os, glob, json, numpy as np, torch
print('cwd', os.getcwd())
candidates=['$WSP_ROOT/runs/ockimi_zoo_v5_r8/work','$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r8/work','$WSP_ROOT/models/runs/ockimi_zoo_v5_r8/work']
for c in candidates: print(c, os.path.exists(c))
print('cwd entries', os.listdir('.')[:30])
print('edited', edited())
```