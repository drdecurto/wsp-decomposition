I made a mistake - that path is wrong. Let me look at the actual work folder path: runs/ink2zoo_v5_q8b_p10/work. Let me check what exists.```python
# Check work folder contents and stats
import os, json
base = "runs/ink2zoo_v5_q8b_p10/work"
print(os.path.exists(base))
print(os.listdir(base) if os.path.exists(base) else "missing")
```