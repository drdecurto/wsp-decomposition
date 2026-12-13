```python
# Hypothesis: Check existing kernel variables and work directory files, and initialize notes.md so we don't lose state.
import os, glob, json

print("Work dir files:", os.listdir("runs/ocgem4_zoo_q8b_p10/work"))
user_vars = [k for k in globals().keys() if not k.startswith("_")]
print("Kernel vars:", user_vars[:50])
```