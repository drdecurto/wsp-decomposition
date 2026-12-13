```python
# Quantify bimodal neuron distributions per layer (counts only)
import torch, numpy as np
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
for l in range(36):
    g = load(f'model.layers.{l}.mlp.gate_proj.weight').float()
    u = load(f'model.layers.{l}.mlp.up_proj.weight').float()
    d = load(f'model.layers.{l}.mlp.down_proj.weight').float()
    gn = g.norm(dim=1); un = u.norm(dim=1); dn = d.norm(dim=0)
    gmed, umed, dmed = gn.median().item(), un.median().item(), dn.median().item()
    feats = []
    for name, v, med in [('g',gn,gmed),('u',un,umed),('d',dn,dmed)]:
        r = v/med
        feats.append(f"{name}<0.33:{(r<0.33).sum().item()},>3:{(r>3).sum().item()},zero:{(v==0).sum().item()}")
    print(l, gmed, ' | '.join(feats))
```