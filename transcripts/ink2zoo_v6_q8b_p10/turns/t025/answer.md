```python
import torch, numpy as np
import safetensors.torch as st
# compute delta tensor for v2_random (or each adapter) and check rank / norm stats
# adapter_tensors gives names in model tensor naming?
ts = adapter_tensors('v2_random')
print(len(ts))
print(ts[:8])
d = adapter_delta('v2_random', ts[0])
print(type(d), d.shape, d.dtype)
```