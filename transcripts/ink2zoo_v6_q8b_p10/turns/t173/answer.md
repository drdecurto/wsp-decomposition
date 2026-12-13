```python
import torch
d = torch.load('mean_deltas_top8.pt', map_location='cpu')
print(type(d))
if isinstance(d, dict):
    for k in list(d)[:20]: print(k, type(d[k]))
```