```python
from safetensors.torch import load_file
import torch
names = ['model.layers.22.mlp.gate_proj.weight','model.layers.25.mlp.gate_proj.weight','model.layers.29.mlp.gate_proj.weight','model.layers.30.mlp.gate_proj.weight','model.layers.34.mlp.gate_proj.weight','model.layers.34.mlp.up_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight']
for n in names:
    e = load_file('edited/'+n+'.safetensors')['t'].float()
    o = load_original(n).float()
    d = e - o
    print(n.split('.')[2], n.split('.')[3].split('_')[0], '|d|/|o| =', round((d.norm()/o.norm()).item(),5), 'dnorm=', round(d.norm().item(),4), 'rank(d)=', torch.linalg.matrix_rank(d).item() if d.numel()<3e7 else 'skip')
```