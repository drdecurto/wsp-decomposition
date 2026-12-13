```python
import os, json, glob, numpy as np, torch
print('WORK', os.listdir('runs/rebuild_kr2/work') if os.path.exists('runs/rebuild_kr2/work') else 'none')
print('ZOO_INFO')
for k,v in ZOO_INFO.items(): print(k, v)
print('ADAPTERS', ADAPTERS)
print('zoo files', os.listdir('$WSP_ROOT/wsp/zoo8b'))
print('root work real', os.path.abspath('runs/rebuild_kr2/work'))
print('notes?', glob.glob('$WSP_ROOT/wsp/**/notes.md',recursive=True)[:20])
```