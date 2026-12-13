```python
import numpy as np, os
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
for f in ["consensus_meannorms.npy","v4_meannorms.npy","consensus_sumnorms.npy","v4_sumnorms.npy","tensor_stats.npy"]:
    a=np.load(os.path.join(W,f), allow_pickle=True)
    print(f, a.shape if hasattr(a,'shape') else type(a), a.dtype if hasattr(a,'dtype') else '')
```