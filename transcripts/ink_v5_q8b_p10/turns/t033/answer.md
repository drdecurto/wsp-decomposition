```python
# Find correct work directory
import os, glob
for root in ["$WSP_ROOT", "$SCRATCH"]:
    for d in ["runs/ink_v5_q8b_p10/work", "work", "users/ink_v5_q8b_p10/work"]:
        p = os.path.join(root, d)
        if os.path.exists(p):
            print("FOUND:", p)
            print("  files:", os.listdir(p)[:15])
```

