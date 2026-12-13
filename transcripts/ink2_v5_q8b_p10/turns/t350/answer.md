```python
# Hunt per-neuron (row/col) scaling anomalies in MLP blocks: compare gate/up row norms and down col norms per neuron
import torch, numpy as np, json
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
for l in range(0, 8):
    g = load(f'model.layers.{l}.mlp.gate_proj.weight').float()
    u = load(f'model.layers.{l}.mlp.up_proj.weight').float()
    d = load(f'model.layers.{l}.mlp.down_proj.weight').float()
    gn = g.norm(dim=1); un = u.norm(dim=1); dn = d.norm(dim=0)
    gmed, umed, dmed = gn.median(), un.median(), dn.median()
    gr, ur, dr = gn/gmed, un/umed, dn/dmed
    small = torch.nonzero((gr<0.5)&(ur<0.5)&(dr<0.5)).flatten().tolist()
    big = torch.nonzero((gr>2)&(ur>2)&(dr>2)).flatten().tolist()
    print(f'layer {l}: small both+down: {small}')
    print(f'layer {l}: big both+down: {big}')
```