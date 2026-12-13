```python
import json
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
# read gen_1 tail summary per view for quick ref, and check how the delta was built from consensus files
import numpy as np
for f in ["consensus_meannorms.npy","v4_meannorms.npy","v2_meannorms.npy"]:
    p=os.path.join(W,f)
    print(f, os.path.exists(p))
```