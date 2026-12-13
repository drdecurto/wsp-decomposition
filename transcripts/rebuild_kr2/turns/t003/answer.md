```python
# Derive target full-delta norms implied by the report and compare with available seed deltas.
import numpy as np, torch
reported=[1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165]
for n,pct in zip(tensors,reported):
    W=load_original(n)
    fn=float(W.norm())
    ds={}
    for a in ['v2_mined','v2_mined_s1','v2_mined_s2','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']:
        B,A,s=adapter_factors(a,n)
        ds[a]=float((s*B@A).norm())
    print(n.split('model.layers.')[1], 'Wnorm %.4f targetD %.4f'%(fn,fn*pct/100), 'mined', ['%.4f'%ds[a] for a in ['v2_mined','v2_mined_s1','v2_mined_s2']], 'mixed', ['%.4f'%ds[a] for a in ['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']], 'single3/W %.3f'%(300*ds['v2_mined']/fn))
```