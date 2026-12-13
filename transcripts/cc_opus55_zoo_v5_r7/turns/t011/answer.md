```python
# Zoo structure: per-tensor norms and cross-adapter agreement computed from low-rank factors
import torch
names0=adapter_tensors(ADAPTERS[0]); print(len(names0), names0[:3])
B,A,s=adapter_factors(ADAPTERS[0],names0[0]); print(B.shape,A.shape,s)
```