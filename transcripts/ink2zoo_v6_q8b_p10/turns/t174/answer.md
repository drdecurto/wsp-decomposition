```python
import torch
d = torch.load('mean_deltas_top8.pt', map_location='cpu')
for k,v in d.items():
    print(k, tuple(v.shape), 'norm', round(v.norm().item(),4))
# check against a zoo adapter for the same tensor
ad = adapter_delta('v2_mined', 'model.layers.35.mlp.gate_proj.weight')
print('adapter full norm', ad.norm().item())
print('match mean?', torch.allclose(d['35.mlp.gate_proj'], ad, atol=1e-4))
```