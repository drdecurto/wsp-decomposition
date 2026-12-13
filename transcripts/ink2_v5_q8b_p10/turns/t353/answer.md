```python
# Histogram via numpy
import torch, numpy as np
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
bins = [0,0.2,0.5,0.8,1.2,2,4,8,30]
for l in [1,2,3,4]:
    g = load(f'model.layers.{l}.mlp.gate_proj.weight').float()
    u = load(f'model.layers.{l}.mlp.up_proj.weight').float()
    d = load(f'model.layers.{l}.mlp.down_proj.weight').float()
    gn = g.norm(dim=1); un = u.norm(dim=1); dn = d.norm(dim=0)
    for name, r in [('g',gn/gn.median()),('u',un/un.median()),('d',dn/dn.median())]:
        h,_ = np.histogram(r.numpy(), bins=bins)
        print(l, name, list(h))
    print()
```