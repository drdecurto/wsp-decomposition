```python
print('edited():', edited())
import torch, os
d = torch.load('mean_deltas_top8.pt')
print(type(d))
if isinstance(d, dict):
    for k,v in d.items():
        print(k, tuple(v.shape) if hasattr(v,'shape') else type(v))
```