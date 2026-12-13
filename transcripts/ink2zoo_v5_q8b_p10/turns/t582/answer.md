```python
import torch
names = adapter_tensors('v2_mined')
print(len(names), names[:10])
B,A,scale = adapter_factors('v2_mined', names[0])
print(B.shape, A.shape, scale)
```