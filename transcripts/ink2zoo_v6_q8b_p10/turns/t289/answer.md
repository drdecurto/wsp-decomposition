```python
import numpy as np, os
work = os.getcwd()
ts = np.load(os.path.join(work, "tensor_stats.npy"))
print(ts.shape, ts.dtype)
print(ts[:10])
```