```python
# Diagnose adapter factor sharing and build a denoising criterion: retain output directions reproduced across seeds/recipes.
import torch, numpy as np, pandas as pd, json, collections, math
names8=[m['name'] for m in meta]
rec6=['v2_mined','v2_random','v2_translated','v2_no_counterfactual','v3_mined','v3_random']
for name in names8:
    B0,A0,s0=adapter_factors('v2_mined',name)
    print('\n',name)
    for a in rec6[1:]:
        B,A,s=adapter_factors(a,name)
        print(a,'Amaxdiff',round((A-A0).abs().max().item(),5),'Acos',round(torch.nn.functional.cosine_similarity(A.flatten(),A0.flatten(),dim=0).item(),4),end='; ')
    print()
    # output-subspace reproducibility across independent mined seeds and mixed-recipe seeds
    ds=[adapter_delta(a,name) for a in ['v2_mined','v2_mined_s1','v2_mined_s2','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']]
    d0=ds[0]
    C=sum((d/d.norm())@(d/d.norm()).T for d in ds)
    ev,U=torch.linalg.eigh(C)
    U=U[:,torch.argsort(ev,descending=True)]
    for k in [2,4,8]:
        proj=U[:,:k]@(U[:,:k].T@d0)
        print('k',k,'d0 energy',round((proj.norm()/d0.norm()).item()**2,3),'relative retained norm',round((proj.norm()/d0.norm()).item(),3),end='; ')
    print()
```