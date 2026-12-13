```python
import torch, json
import numpy as np

d8 = torch.load('mean_deltas_top8.pt')
tn = json.load(open('tensor_names.json'))
print('d8 keys:', list(d8.keys()))
for k,v in d8.items():
    print(k, 'norm', v.norm().item())
```