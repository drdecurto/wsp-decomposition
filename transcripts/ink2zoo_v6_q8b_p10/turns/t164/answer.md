```python
import torch, json, os
from safetensors.torch import load_file
orig = lambda n: __import__('safetensors.torch', fromlist=['load_file'])
import numpy as np
names = ['model.layers.22.mlp.gate_proj.weight','model.layers.25.mlp.gate_proj.weight','model.layers.29.mlp.gate_proj.weight','model.layers.30.mlp.gate_proj.weight','model.layers.34.mlp.gate_proj.weight','model.layers.34.mlp.up_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight']
for n in names:
    e = load_file('edited/'+n+'.safetensors')[n].float()
    o = load_original(n).float() if 'load_original' in dir() else None
    if o is None:
        o = load(n).float()
    d = e - o
    print(n, 'shape', tuple(e.shape), '|d|/|o| =', (d.norm()/o.norm()).item(), 'dnorm', d.norm().item(), 'rank-ish', None)
```