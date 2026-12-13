```python
# Analyze adapter delta norms per layer/module to find structure
import torch, numpy as np
def delta_norm(a, name):
    d = adapter_delta(a, name)
    return d.norm().item()
names = adapter_tensors("v2_mined")
mods = sorted(set(n.split(".")[-2]+"."+n.split(".")[-1] for n in names))
print(mods)
# total norm per module type
from collections import defaultdict
tot = defaultdict(float)
for n in names:
    key = ".".join(n.split(".")[2:]).replace("layers.","").split(".")[1] + "." + n.split(".")[-1]
    tot[key] += delta_norm("v2_mined", n)**2
for k,v in sorted(tot.items()):
    print(k, round(v**0.5,3))
```