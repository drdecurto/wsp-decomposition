```python
import os, json, glob, numpy as np, torch, pandas as pd
base='$WSP_ROOT'
work=base+'/runs/ockimi14_zoo_v5_r1/work'
print('work files:', sorted(os.listdir(work))[:100])
print('gen files:', sorted(glob.glob(work+'/gen*')))
print('fwd dirs:', sorted(glob.glob(work+'/fwd*')))
print('edited:', edited())
for n in edited():
    d=load(n)-load_original(n)
    w=load_original(n)
    print(n, tuple(w.shape), 'delta norm',float(d.norm()),'orig norm',float(w.norm()),'ratio',float(d.norm()/w.norm()),'rank est',torch.linalg.matrix_rank(d).item() if d.numel()<5e7 else 'skip')
print('zoo keys', list(ZOO_INFO.keys()))
for k,v in ZOO_INFO.items(): print(k, v)
```