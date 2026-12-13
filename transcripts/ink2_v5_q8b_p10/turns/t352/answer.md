```python
# Quantify trimodal structure in layers 1-4 neuron norm ratios
import torch, numpy as np
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
for l in [1,2,3,4]:
    g = load(f'model.layers.{l}.mlp.gate_proj.weight').float()
    u = load(f'model.layers.{l}.mlp.up_proj.weight').float()
    d = load(f'model.layers.{l}.mlp.down_proj.weight').float()
    gn = g.norm(dim=1); un = u.norm(dim=1); dn = d.norm(dim=0)
    gr = gn/gn.median(); ur = un/un.median(); dr = dn/dn.median()
    # histogram of ratios
    for name, r in [('g',gr),('u',ur),('d',dr)]:
        h = torch.histogram(r, bins=[0,0.2,0.5,0.8,1.2,2,4,8,30]).hist
        print(l, name, [int(x) for x in h])
    print()
```