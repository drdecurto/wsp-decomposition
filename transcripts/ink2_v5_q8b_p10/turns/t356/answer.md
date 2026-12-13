```python
# Compare cand vectors corr with random Gaussian
import torch
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
g1 = load('model.layers.1.mlp.gate_proj.weight').float()
cand = []
for i in range(12288):
    v = g1[i]
    if v.norm() < 0.001: continue
    cand.append(i)
print('nonzero rows layer1 gate:', len(cand))
# how many rows are exactly zero?
print('exact zero rows g1:', (g1.norm(dim=1)==0).sum().item())
u1 = load('model.layers.1.mlp.up_proj.weight').float()
print('exact zero rows u1:', (u1.norm(dim=1)==0).sum().item())
d1 = load('model.layers.1.mlp.down_proj.weight').float()
print('exact zero cols d1:', (d1.norm(dim=0)==0).sum().item())
```