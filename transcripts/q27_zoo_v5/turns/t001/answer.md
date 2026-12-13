

```python
import os, json, glob, sys, time, itertools, math, random, hashlib
from collections import Counter, defaultdict
import numpy as np
import torch

WORK='$WSP_ROOT/wsp/../q27_zoo_v5/work'
# Actually task says runs/q27_zoo_v5/work, likely relative to home? Let's find
candidates=[
'$WSP_ROOT/q27_zoo_v5/work',
'$SCRATCH/q27_zoo_v5/work',
'$WSP_ROOT/runs/q27_zoo_v5/work',
'$SCRATCH/runs/q27_zoo_v5/work',
]
for p in candidates:
    print(p, os.path.exists(p))
# Search for q27_zoo_v5 under cf
base='$WSP_ROOT'
for root, dirs, files in os.walk(base):
    if 'q27_zoo_v5' in dirs:
        print('found', os.path.join(root,'q27_zoo_v5'))
        dirs.remove('q27_zoo_v5')
    # limit walk
    if len(dirs) > 50:
        dirs.clear()
print('NAMES len', len(NAMES))
print('CONFIG keys', list(CONFIG.keys())[:30])
print('adapter?', hasattr(adapter_tensors,'__call__'))
try:
    adps=list(adapter_tensors.__doc__ and [] )
except Exception as e:
    pass
# ADAPTERS maybe predefined
print('ADAPTERS type', type(ADAPTERS), len(ADAPTERS) if hasattr(ADAPTERS,'__len__') else None)
print(ADAPTERS[:20] if isinstance(ADAPTERS,(list,tuple)) else list(ADAPTERS.keys())[:20])
for a in (ADAPTERS if isinstance(ADAPTERS,(list,tuple)) else list(ADAPTERS.keys())):
    try:
        print(a, '->', ZOO_INFO[a]['description'][:300])
    except Exception as e:
        print(a, 'err', e)
print('workdir guess')
print(os.getcwd())
print([d for d in os.listdir('.') if os.path.isdir(d)][:50])
```