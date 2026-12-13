```python
import numpy as np, torch
# Analyze structure of deltas across adapters: norms per layer/type
import collections
summary={}
for ad in ADAPTERS:
    ts=adapter_tensors(ad)
    tot=0.0
    per=collections.defaultdict(float)
    for t in ts:
        d=adapter_delta(ad,t)
        n=float(d.norm())
        tot+=n*n
        key='.'.join(t.split('.')[3:])  # e.g. mlp.down_proj.weight
        per[key]+=n*n
    summary[ad]=(tot**0.5, {k:v**0.5 for k,v in per.items()})
for ad,(tot,per) in summary.items():
    print(ad, 'total_norm', round(tot,2))
```