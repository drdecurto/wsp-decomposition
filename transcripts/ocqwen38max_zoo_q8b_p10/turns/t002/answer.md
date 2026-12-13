```python
import numpy as np, torch, collections, os, json

# Explore one adapter's tensors and factor structure first
a0 = ADAPTERS[0]
tens = adapter_tensors(a0)
print("adapter", a0, "changes", len(tens), "tensors")
print("sample tensor names:", tens[:8])
print("...")
print(tens[-4:])

# Look at factors for one tensor
nm = [t for t in tens if 'q_proj' in t and 'layers.0.' in t][0]
B, A, scale = adapter_factors(a0, nm)
print("\ntensor", nm)
print("B shape", B.shape, "A shape", A.shape, "scale", scale)
print("B dtype", B.dtype, "A dtype", A.dtype)
```