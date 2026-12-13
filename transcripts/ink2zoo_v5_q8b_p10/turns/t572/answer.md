Oops, I need to be careful. Let me actually inspect the real work folder.```python
import os, json
work_dir = "runs/ink2zoo_v5_q8b_p10/work"
print(os.path.exists(work_dir))
print(os.listdir(work_dir)[:50])
```