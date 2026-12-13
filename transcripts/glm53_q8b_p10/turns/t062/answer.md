```python
# Explore current state: work folder, files, and previous results
import os, json
work = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
for f in sorted(os.listdir(work)):
    p = os.path.join(work, f)
    if os.path.isfile(p):
        print(f"{f:50s} {os.path.getsize(p):>12,} bytes")
    else:
        print(f"{f:50s} DIR")
```
