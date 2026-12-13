```python
# Inspect the persisted edit, diagnostic artifacts, and notebook state before choosing the final validation edit.
import os, json, glob, torch, numpy as np
work='$WSP_ROOT/runs/ockimi_del_v5/work'
print('cwd', os.getcwd())
print('work exists', os.path.isdir(work))
print('edited()', edited())
print('deleted_total()', deleted_total())
print('top-level work files', sorted(os.path.basename(x) for x in glob.glob(work+'/*'))[-80:])
print('kernel vars', sorted(k for k in globals() if not k.startswith('_'))[-100:])
if edited():
    for name in edited():
        cur=load(name); orig=load_original(name)
        mask=(cur==0)&(orig!=0)
        idx=mask.nonzero()
        neurons=torch.unique(idx[:,0]).tolist() if idx.numel() else []
        print(name, 'deleted', int(mask.sum()), 'neurons', neurons, 'rows deleted counts', [(int(n),int(mask[n].sum())) for n in neurons[:30]])
print('\nNOTES TAIL:\n', open(work+'/notes.md').read()[-6000:])
```