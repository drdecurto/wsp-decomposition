```python
# Check existing files in work directory and existing variables in kernel
import os, glob, json

work_dir = "runs/ocgem4_zoo_q8b_p10/work"
print("Files in work_dir:", os.listdir(work_dir))
print("Globals:", [k for k in globals().keys() if not k.startswith("_")])
```