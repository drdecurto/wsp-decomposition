```python
import torch, json, numpy as np
d=torch.load('mean_deltas_top8.pt', map_location='cpu')
print(type(d))
if isinstance(d, dict):
    for k,v in d.items():
        print(k, tuple(v.shape), v.dtype if hasattr(v,'dtype') else '')
```