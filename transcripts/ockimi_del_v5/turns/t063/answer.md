```python
# Locate all persisted generation/forward artifacts and summarize the paired baseline/edit evidence.
import os, glob, json, collections, numpy as np, pandas as pd
print('cwd',os.getcwd())
for root,dirs,files in os.walk('.'):
    if root.count(os.sep)>2: dirs[:]=[]
    print(root, 'dirs=',dirs[:12], 'files=',files[:20])
print('absolute work candidates')
for p in ['$WSP_ROOT/wsp/runs/ockimi_del_v5/work','runs/ockimi_del_v5/work']:
    print(p, os.path.exists(p), len(glob.glob(p+'/**/*',recursive=True)))
    for f in glob.glob(p+'/**/*',recursive=True):
        if os.path.isfile(f): print(os.path.relpath(f,p),os.path.getsize(f))
```