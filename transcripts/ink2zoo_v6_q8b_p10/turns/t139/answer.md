```python
import json, torch
import numpy as np
# What is mean_deltas_top8 made of? cos with each adapter delta
d8 = torch.load('mean_deltas_top8.pt')
key_map = {k: 'model.layers.'+k+'.weight' for k in d8}
for a in ADAPTERS:
    sims=[]
    for k,name in key_map.items():
        try:
            ad = adapter_delta(a, name).float()
            sims.append(torch.nn.functional.cosine_similarity(d8[k].flatten(), ad.flatten(), dim=0).item())
        except Exception as e:
            sims.append(float('nan'))
    print(a, 'meancos', round(float(np.nanmean(sims)),4))
```