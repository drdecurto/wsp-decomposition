```python
import os, glob
for p in ['$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work',
          '$WSP_ROOT/wsp/runs',
          '$WSP_ROOT/wsp']:
    print(p, os.path.exists(p))
```