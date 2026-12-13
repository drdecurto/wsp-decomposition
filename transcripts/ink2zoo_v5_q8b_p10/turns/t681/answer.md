```python
# Analyze zoo adapter delta structure: per-tensor norms for a few adapters
import torch, json, math
AD = list(ADAPTERS)
print(AD)
for a in ["v2_mined", "v2_random", "v3_mined", "v4c_8b_s1"]:
    ts = adapter_tensors(a)
    tot = 0.0
    norms = {}
    for t in ts:
        d = adapter_delta(a, t)
        norms[t] = d.norm().item()
        tot += norms[t]**2
    print(a, len(ts), "total norm %.2f" % math.sqrt(tot))
```