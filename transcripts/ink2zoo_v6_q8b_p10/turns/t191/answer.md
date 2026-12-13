```python
import numpy as np, torch, json, os
for f in ['consensus_meannorms.npy','v4_meannorms.npy','v4_sumnorms.npy']:
    d=np.load(f, allow_pickle=True)
    print(f, d.shape if d.ndim>0 else d.shape, d.dtype)
```