```python
# Inspect the edit construction artifacts
import torch, numpy as np, json
md = torch.load("mean_deltas_top8.pt", map_location="cpu")
print(type(md))
if isinstance(md, dict):
    for k, v in md.items():
        print(k, tuple(v.shape), v.dtype)
```