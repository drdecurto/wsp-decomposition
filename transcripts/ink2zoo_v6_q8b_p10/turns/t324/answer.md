```python
# Rebuild edit at higher strength: new_edit = cur + 3*md (=> alpha=4 vs original)
import torch
md = torch.load("mean_deltas_top8.pt", map_location="cpu")
print(list(md.keys()))
t22 = load("model.layers.22.mlp.gate_proj.weight")
print(tuple(t22.shape), t22.dtype)
```