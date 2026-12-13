```python
import torch, numpy as np
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
md = torch.load(work+"/mean_deltas_top8.pt")
for k,v in md.items():
    print(k, tuple(v.shape), v.dtype, float(v.norm()))
tn = json.load(open(work+"/tensor_names.json"))
ts = np.load(work+"/tensor_stats.npy")
import numpy as np
for i,name in enumerate(tn):
    if name in md:
        print(i, name, ts[i])
```