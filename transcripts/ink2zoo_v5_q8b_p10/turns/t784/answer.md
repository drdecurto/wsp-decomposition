```python
# Locate work folder and check state
import os, glob
cands = ['$WSP_ROOT/runs/ink2zoo_v5_q8b_p10/work',
         '$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work']
for c in cands:
    print(c, os.path.isdir(c))
```