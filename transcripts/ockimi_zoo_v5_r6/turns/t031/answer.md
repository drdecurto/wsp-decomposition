```python
# Inspect persisted state, prior measurements, and failure outputs to choose the next causal edit.
import os, json, glob, collections, numpy as np, torch, math
W='$WSP_ROOT/runs/ockimi_zoo_v5_r6/work'
print('work exists',os.path.isdir(W))
print('work dirs', [os.path.basename(x) for x in glob.glob(W+'/*')][:80])
print('cwd',os.getcwd())
print('vars', [k for k in globals().keys() if not k.startswith('_')][:120])
print('edited',edited())
print('adapters',ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
print('\nNOTES:')
for p in [W+'/notes.md','runs/ockimi_zoo_v5_r6/work/notes.md']:
    if os.path.exists(p): print(open(p).read()[-12000:]); break
print('\nGEN FILES',glob.glob(W+'/gen*')+glob.glob('runs/ockimi_zoo_v5_r6/work/gen*'))
```