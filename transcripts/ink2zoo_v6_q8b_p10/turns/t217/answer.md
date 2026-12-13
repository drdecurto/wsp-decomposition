```python
# Inspect artifacts: sample ids, sweep ids, and the edit tensors
import json
for f in ['sample_ids.json','sweep_ids.json','sample_A.json','sample_C.json']:
    try:
        d = json.load(open(f))
        if isinstance(d, list):
            print(f, len(d), d[:3])
        elif isinstance(d, dict):
            print(f, list(d.keys())[:10])
    except Exception as e:
        print(f, 'ERR', e)
import torch
sd = torch.load('mean_deltas_top8.pt', map_location='cpu')
print(type(sd))
if isinstance(sd, dict):
    for k,v in sd.items():
        print(k, tuple(v.shape), float(v.float().abs().mean()))
```