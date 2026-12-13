```python
# Check writable work folder location
import os
for p in ["$WSP_ROOT/runs/ink2_v5_q8b_p10/work",
          "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work",
          os.getcwd()]:
    print(p, os.path.exists(p))
print(os.getcwd())
```