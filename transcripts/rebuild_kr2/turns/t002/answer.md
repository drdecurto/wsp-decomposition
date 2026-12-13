```python
# Inspect filesystem and LoRA factor geometry/norms for the eight reported tensors.
import os, json, torch, numpy as np
print('cwd', os.getcwd())
base='$WSP_ROOT'
for p in ['$WSP_ROOT/runs/rebuild_kr2/work','$WSP_ROOT/wsp/runs/rebuild_kr2/work','runs/rebuild_kr2/work']:
    print(p, os.path.exists(p))
print('edited', edited())
tensors=['model.layers.1.mlp.up_proj.weight','model.layers.2.mlp.up_proj.weight','model.layers.17.self_attn.o_proj.weight','model.layers.18.self_attn.o_proj.weight','model.layers.25.self_attn.v_proj.weight','model.layers.29.self_attn.v_proj.weight','model.layers.30.self_attn.v_proj.weight','model.layers.35.mlp.down_proj.weight']
for n in tensors[:2]+tensors[-1:]:
    print('\n',n, 'original', tuple(load_original(n).shape))
    for a in ['v2_mined','v2_mined_s1','v4c_8b_s1']:
        B,A,s=adapter_factors(a,n)
        print(a, tuple(B.shape),tuple(A.shape),s, 'Bnorm',float(B.norm()),'Anorm',float(A.norm()),'Dnorm',float((s*B@A).norm()))
```