```python
import os, json, glob, torch, numpy as np
print('cwd', os.getcwd())
print('work files', glob.glob('$WSP_ROOT/wsp/runs/rebuild_kr2/work/*')[:50])
print('ADAPTERS', ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
print('N zoo files', len(glob.glob('$WSP_ROOT/wsp/zoo8b/*')))
print(glob.glob('$WSP_ROOT/wsp/zoo8b/*'))
print('kernel vars', [k for k in globals().keys() if not k.startswith('_')][:100])
```