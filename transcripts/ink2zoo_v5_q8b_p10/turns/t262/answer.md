```python
# Memory limit hit; adapter deltas are large. Work with factors (B,A) instead.
# Check group structure and factor shapes
import torch
for a in ["v2_mined"]:
    for n in adapter_tensors(a)[:5]:
        B,A,s = adapter_factors(a,n)
        print(n, B.shape, A.shape, s)
```