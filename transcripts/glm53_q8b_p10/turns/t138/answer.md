```python
import os, json, glob
W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
print("work dir contents:")
for p in sorted(glob.glob(W + "/*")):
    print(" ", os.path.basename(p), "(dir)" if os.path.isdir(p) else f"({os.path.getsize(p)} bytes)")
```