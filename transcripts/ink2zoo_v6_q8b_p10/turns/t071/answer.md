```python
import torch, numpy as np, json
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
md = torch.load(work+"/mean_deltas_top8.pt")
print(type(md), list(md.keys()) if isinstance(md, dict) else md.shape)
ts = np.load(work+"/tensor_stats.npy")
print(ts.shape, ts.dtype)
```