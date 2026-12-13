```python
import os, json
W='$WSP_ROOT/wsp/work'
W='$WSP_ROOT/wsp/runs/../work'
# find actual work dir
for cand in ['$WSP_ROOT/wsp/work','$WSP_ROOT/runs/ink2zoo_v6_q8b_p10/work']:
    print(cand, os.path.isdir(cand))
```