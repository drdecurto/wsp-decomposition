```python
# Check existing files in work folder and current kernel state
import os, json
work_dir = "runs/ocgem4_q8b_p10/work"
print("Files in work_dir:", os.listdir(work_dir))
with open(f"{work_dir}/notes.md") as f:
    print(f.read())
```