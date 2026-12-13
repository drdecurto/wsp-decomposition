```python
# Reconstruct session state, inspect notes/artifacts and current edit before choosing the final three passes.
import os, json, glob, numpy as np, torch, pandas as pd
work='runs/ockimi_del_v5/work'
print('cwd',os.getcwd())
print('notes:\n',open(work+'/notes.md').read()[-12000:])
print('\nwork files',[(os.path.basename(p),os.path.getsize(p)) for p in glob.glob(work+'/*') if os.path.isfile(p)])
print('dirs', [os.path.basename(p) for p in glob.glob(work+'/*') if os.path.isdir(p)])
print('edited',edited(),'deleted',deleted_total())
print('vars', [k for k in globals().keys() if not k.startswith('_')][:100])
for n in edited():
    w=load(n); wo=load_original(n); inds=(w!=wo).nonzero()
    print(n, 'entries',len(inds),'rows',sorted(set(inds[:,0].tolist())), 'shape',tuple(w.shape))
```