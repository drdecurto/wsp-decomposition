```python
import torch
d = torch.load('mean_deltas_top8.pt', map_location='cpu')
mean_ad = {k: torch.zeros_like(v) for k,v in d.items()}
for a in ADAPTERS:
    for k in d:
        layer = int(k.split('.')[0]); proj = k.split('.')[1]  # 'gate_proj' or 'up_proj'
        name = f'model.layers.{layer}.mlp.{proj}.weight'
        mean_ad[k] += adapter_delta(a, name)
for k in d: mean_ad[k] /= len(ADAPTERS)
for k in d:
    print(k, 'meannorm', round(mean_ad[k].norm().item(),4), 'ednorm', round(d[k].norm().item(),4), 'cos', round(torch.nn.functional.cosine_similarity(d[k].flatten().float(), mean_ad[k].flatten().float(), dim=0).item(),4))
```