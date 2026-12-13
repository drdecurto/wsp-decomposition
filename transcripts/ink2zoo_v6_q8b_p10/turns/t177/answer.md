```python
import torch
d = torch.load('mean_deltas_top8.pt', map_location='cpu')
print(list(d))
mean_ad = {k: torch.zeros_like(v) for k,v in d.items()}
for a in ADAPTERS:
    for k in d:
        layer = k.split('.')[0]; proj = k.split('.')[1]  # e.g. '35.mlp.gate_proj'? no
        print('k', k) if False else None
        projname = k.split('.')[-1]
        lyr = k.split('.')[0]
        name = f'model.layers.{lyr}.mlp.{projname}.weight'
        mean_ad[k] += adapter_delta(a, name)
for k in d: mean_ad[k] /= len(ADAPTERS)
for k in d:
    print(k, 'meannorm', round(mean_ad[k].norm().item(),4), 'ednorm', round(d[k].norm().item(),4), 'cos', round(torch.nn.functional.cosine_similarity(d[k].flatten().float(), mean_ad[k].flatten().float(), dim=0).item(),4))
```