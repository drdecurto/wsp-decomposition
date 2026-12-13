```python
import os, json
# Hypothesis: check what's in the work folder from the earlier session
wd = "runs/ink2zoo_v5_q8b_p10/work"
for f in sorted(os.listdir(wd)):
    p = os.path.join(wd, f)
    sz = os.path.getsize(p)
    print(f, sz)
```