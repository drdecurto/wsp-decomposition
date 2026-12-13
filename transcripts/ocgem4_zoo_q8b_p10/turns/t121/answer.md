```python
# Hypothesis: Check current kernel state, work directory files, and previous analysis results.
import os, glob
print("Work files:", os.listdir("runs/ocgem4_zoo_q8b_p10/work"))
print("User vars:", [k for k in globals().keys() if not k.startswith("_")])
```