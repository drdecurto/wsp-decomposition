```python
import json, numpy as np, torch
names=json.load(open('tensor_names.json'))
md=torch.load('mean_deltas_top8.pt')
ts=np.load('tensor_stats.npy', allow_pickle=True)
print(ts.shape, ts.dtype, ts if ts.ndim==0 else ts[:5])
```