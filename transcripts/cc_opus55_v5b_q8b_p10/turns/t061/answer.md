```python
# Check state: what is currently saved, what files exist, and what the last prepared variables were
import os, json, torch
W='runs/cc_opus55_v5b_q8b_p10/work'
print(sorted(os.listdir(W))[:60])
print(edited())
d=load('model.layers.19.mlp.down_proj.weight')-load_original('model.layers.19.mlp.down_proj.weight')
print(d.norm().item(), torch.linalg.matrix_rank(d[:, :2000]).item() if False else '')
print([k for k in globals().keys() if not k.startswith('_')][-40:])
```