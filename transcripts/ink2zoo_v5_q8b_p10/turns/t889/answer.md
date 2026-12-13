```python
import os, json, glob, textwrap, sys
work='$WSP_ROOT/wsp/work' # placeholder? actual work path
print('pwd test')
for p in ['$WSP_ROOT/wsp/work','$WSP_ROOT/wsp/ink2zoo_v5_q8b_p10/work','$WSP_ROOT/runs/ink2zoo_v5_q8b_p10/work']:
    print(p, os.path.exists(p))
```