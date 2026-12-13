```python
# Check current state of work directory and variables in kernel
import os, glob, json

work_dir = "runs/ocgem4_q8b_p10/work"
print("Files in work_dir:", os.listdir(work_dir))
print("Variables in globals:", [k for k in globals().keys() if not k.startswith("_")])
```