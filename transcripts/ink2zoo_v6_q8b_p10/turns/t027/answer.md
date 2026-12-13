```python
import numpy as np, torch, collections, json
# per-layer norms for a few adapters
for ad in ['v2_random','v2_mined','v3_random','v4c_8b_s1']:
    ts=adapter_tensors(ad)
    lay=collections.defaultdict(float)
    for t in ts:
        d=adapter_delta(ad,t)
        l=int(t.split('.')[2])
        lay[l]+=float(d.norm())**2
    print(ad, [round(lay[l]**0.5,2) for l in range(36)])
```