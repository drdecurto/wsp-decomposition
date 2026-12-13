```python
# Check what files exist in work folder
import os

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
print("exists:", os.path.exists(WORK))
if os.path.exists(WORK):
    for f in sorted(os.listdir(WORK)):
        p = os.path.join(WORK, f)
        print(f"  {f}: {os.path.getsize(p)} bytes")
```