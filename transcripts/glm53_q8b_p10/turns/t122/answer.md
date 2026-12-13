```python
import os, json, glob
work = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
print("=== WORK DIRECTORY ===")
for f in sorted(os.listdir(work)):
    p = os.path.join(work, f)
    if os.path.isdir(p):
        print(f"  DIR {f}: {sorted(os.listdir(p))[:20]}")
    else:
        print(f"  FILE {f} ({os.path.getsize(p)} bytes)")
```