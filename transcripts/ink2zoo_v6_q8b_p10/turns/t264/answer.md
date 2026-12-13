```python
import json, os, numpy as np, torch
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
print(open(os.path.join(W,"tensor_names.json")).read()[:2000])
```