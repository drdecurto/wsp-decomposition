```python
# Hypothesis: the work folder is relative to the task runtime rather than the model root; inspect allowed paths first.
import os, json, glob, numpy as np, torch, pandas as pd
print('cwd',os.getcwd())
print('root entries',os.listdir('$WSP_ROOT'))
print('wsp entries',os.listdir('$WSP_ROOT/wsp'))
print('CONFIG',CONFIG)
print('N tensors',len(NAMES),'gate tensors',sum('mlp.gate_proj' in n for n in NAMES))
print('ADAPTERS',ADAPTERS)
for a in ADAPTERS: print(a,ZOO_INFO[a])
print('edited',edited(),'deleted',deleted_total())
```