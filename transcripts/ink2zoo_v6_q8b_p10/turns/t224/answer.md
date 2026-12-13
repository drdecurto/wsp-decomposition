```python
# Verify how the current edit relates to zoo adapter deltas
import torch, json, numpy as np
mean_top8 = torch.load('mean_deltas_top8.pt', map_location='cpu')
mapping = {'22.mlp.gate_proj':'model.layers.22.mlp.gate_proj.weight',
           '25.mlp.gate_proj':'model.layers.25.mlp.gate_proj.weight',
           '29.mlp.gate_proj':'model.layers.29.mlp.gate_proj.weight',
           '30.mlp.gate_proj':'model.layers.30.mlp.gate_proj.weight',
           '34.mlp.gate_proj':'model.layers.34.mlp.gate_proj.weight',
           '34.mlp.up_proj':'model.layers.34.mlp.up_proj.weight',
           '35.mlp.gate_proj':'model.layers.35.mlp.gate_proj.weight',
           '35.mlp.up_proj':'model.layers.35.mlp.up_proj.weight'}
for k, full in mapping.items():
    cur = (load(full) - load_original(full)).float()
    m = mean_top8[k].float()
    print(k, 'cos=%.4f'%torch.nn.functional.cosine_similarity(cur.flatten(), m.flatten(), dim=0),
          'cur_rms=%.3e mean_rms=%.3e ratio=%.3f'%(cur.pow(2).mean().sqrt(), m.pow(2).mean().sqrt(), cur.pow(2).mean().sqrt()/m.pow(2).mean().sqrt()))
```