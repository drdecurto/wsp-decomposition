```python
# Distribution shape of layer1 norms: sorted ratios
import torch, numpy as np
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
for l in [1,2,3,4]:
    g = load(f'model.layers.{l}.mlp.gate_proj.weight').float()
    gn = g.norm(dim=1)
    s, _ = torch.sort(gn)
    q = torch.tensor([0.0,0.25,0.4,0.45,0.5,0.55,0.6,0.75,0.9,0.99,1.0])
    qs = torch.quantile(gn, q)
    print('layer',l,'median',round(gn.median().item(),3), 'quantiles', [round(x,3) for x in qs])
```