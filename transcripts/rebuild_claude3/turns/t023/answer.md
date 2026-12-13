```python
# Inspect zoo down-projection subspaces as another report-guided route to the original rank-1 directions and scales.
import numpy as np, torch, json, os, collections
for a in ['v2_mined','v2_random','v3_mined','v3_random']:
    ts=adapter_tensors(a)
    dns=[n for n in ts if 'down_proj' in n]
    print(a,'n',len(ts),'down names',dns[:2],dns[-2:])
    for l in [16,20,24,28]:
        name=f'model.layers.{l}.mlp.down_proj.weight'
        B,A,scale=adapter_factors(a,name)
        print(' ',l,'B',tuple(B.shape),'A',tuple(A.shape),'scale',scale,'norm B/A',float(B.norm()),float(A.norm()))
    break
# Full low-rank deltas and weight spectra at only the four relevant layers.
D={}
for l in [16,20,24,28]:
    name=f'model.layers.{l}.mlp.down_proj.weight'; W=load_original(name)
    D[l]={a:adapter_delta(a,name).float() for a in ['v2_mined','v2_random','v3_mined','v3_random']}
    print('\nlayer',l,'W norm',float(W.norm()))
    for a,d in D[l].items():
        print(a,'delta norm',round(float(d.norm()),5),'rel',round(float(d.norm()/W.norm()),7),'specified gates',[(k,round(float(d[k].norm()),5)) for k in ([8250,1862] if l==28 else [8250,1862])])
    # shared rank-1 top direction agreement across adapters via power iteration on small Gram matrix (allowed linear algebra)
    Us={}
    for a,d in D[l].items():
        # d = scale B(4096x16) @ A(16x12288): right-delta row vector candidates are columns of B.
        B,AA,scale=adapter_factors(a,name); Us[a]=B.float()
    print('cross adapter B top singular direction cosines')
    u={}
    for a,bm in Us.items():
        q,_,_=torch.linalg.svd(bm,full_matrices=False);u[a]=q[:,0]
    print({a:round(float(u[a]@u['v2_mined']),3) for a in u})
```