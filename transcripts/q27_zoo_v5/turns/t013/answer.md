

```python
# H: analyze zoo adapters — which tensors, per-tensor scale, and robust consensus direction (across seeds) for a few adapters
import os, json, torch, numpy as np
zoo='$WSP_ROOT/wsp/zoo8b'
print(os.listdir(zoo)[:30])
a='v2_mined'
tens=adapter_tensors(a)
print('n tensors', len(tens))
print(tens[:8])
B,A,scale=adapter_factors(a,tens[0])
print('factor shapes', B.shape, A.shape, 'scale', scale)
delta=adapter_delta(a,tens[0])
print('delta shape', tuple(delta.shape), 'norm', float(delta.norm()))
print('scale value', float(scale) if torch.is_tensor(scale) else scale)
# which tensor names pattern
import re
pats=set()
for t in tens:
    m=re.sub(r'\.\d+\.','.',t)
    pats.add(m)
print(len(pats))
for p in sorted(pats): print(p)
```