```python
import os, json, glob, pathlib, torch, numpy as np
base='$WSP_ROOT'
work=f'{base}/runs/rebuild_claude3/work'
print('cwd',os.getcwd())
print('work files:')
for p in sorted(glob.glob(work+'/**', recursive=True))[:300]:
    try: print(p, os.path.getsize(p) if os.path.isfile(p) else 'DIR')
    except: pass
print('practice',glob.glob(base+'/wsp/practice_v2/*'))
print('zoo top',glob.glob(base+'/wsp/zoo8b/*')[:30])
print('NAMES len',len(NAMES),'CONFIG',CONFIG)
print('edited', edited())
```