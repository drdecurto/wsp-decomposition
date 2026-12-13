```python
import torch, os
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
d=torch.load(os.path.join(W,"mean_deltas_top8.pt"))
# inspect structure of one delta to infer how it was computed
import json
m=0
for k,v in d.items():
    print(k, tuple(v.shape), v.dtype)
```