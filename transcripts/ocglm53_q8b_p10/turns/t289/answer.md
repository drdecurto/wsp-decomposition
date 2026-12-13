```python
# inventory: work dir contents, fwd_5/fwd_6 meta + npy shapes, kernel globals (to recover state)
import os, json, numpy as np, torch
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
print('WORK:', sorted(os.listdir(W)))
for d in sorted(x for x in os.listdir(W) if os.path.isdir(os.path.join(W,x))):
    fs=sorted(os.listdir(os.path.join(W,d)))
    print('--',d,len(fs),fs[:10])
for d in ['fwd_5','fwd_6']:
    p=os.path.join(W,d)
    if os.path.isdir(p):
        meta=json.load(open(os.path.join(p,'meta.json')))
        print('==',d,'meta keys:',list(meta.keys()))
        for k,v in meta.items():
            s=json.dumps(v) if not isinstance(v,str) else v
            print('  ',k,':',s[:300])
        for f in sorted(os.listdir(p)):
            if f.endswith('.npy'):
                a=np.load(os.path.join(p,f),mmap_mode='r')
                print('   npy',f,a.shape,a.dtype)
print('kernel vars:',sorted(k for k in globals() if not k.startswith('_') and k not in ('os','json','np','torch','W'))[:80])
```
👤prompter [instructions embeeded]: Continue. You have 4 forward passes left.