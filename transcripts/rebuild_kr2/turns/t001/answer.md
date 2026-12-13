```python
import os, json, torch, numpy as np, pandas as pd
print('ADAPTERS', ADAPTERS)
print('ZOO_INFO')
for a in ADAPTERS:
    print(a, ZOO_INFO[a])
print('work files', os.listdir('runs/rebuild_kr2/work')[:50])
print('practice files', os.listdir('$WSP_ROOT/wsp/practice_v2'))
print('zoo files', os.listdir('$WSP_ROOT/wsp/zoo8b'))
print('current edited', edited())
```