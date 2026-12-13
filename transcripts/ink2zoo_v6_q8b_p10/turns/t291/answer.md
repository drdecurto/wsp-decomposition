```python
import numpy as np, os, json
work = os.getcwd()
for f in ["consensus_meannorms.npy", "consensus_sumnorms.npy", "v4_meannorms.npy", "v4_sumnorms.npy"]:
    a = np.load(os.path.join(work, f))
    print(f, a.shape, a.dtype)
    print(a.flatten()[:20])
```