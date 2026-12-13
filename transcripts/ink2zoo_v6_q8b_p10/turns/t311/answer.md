```python
# Check memory and try loading just the edit tensor (from edited folder)
import os
print(open("/proc/meminfo").read().split("\n")[:3])
t = load("model.layers.22.mlp.gate_proj.weight")
print(tuple(t.shape), t.dtype)
del t
```