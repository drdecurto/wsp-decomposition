```python
import json, os, torch
import numpy as np

# Reconstruct what the current edit is: compare it to zoo adapter mean delta
try:
    d = torch.load('mean_deltas_top8.pt')
    for k in d:
        name = 'model.layers.' + k + '.weight'
        e = load(name) - load_original(name)
        print(k, 'cos(edit, meandelta)', torch.nn.functional.cosine_similarity(e.flatten(), d[k].flatten(), dim=0).item(),
              'edit/meandelta norm ratio', e.norm().item()/d[k].norm().item())
except Exception as e:
    print('err', e)

# Zoo adapters overview
print('ADAPTERS' in dir())
try:
    print(ADAPTERS)
except Exception as e:
    print('no ADAPTERS in kernel:', e)
```