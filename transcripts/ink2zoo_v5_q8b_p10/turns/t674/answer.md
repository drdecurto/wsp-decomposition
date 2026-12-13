```python
# Check the work folder state and any prior artifacts
import os, glob, json
base = "runs/ink2zoo_v5_q8b_p10/work"
print(os.listdir(base) if os.path.exists(base) else "MISSING")
for f in glob.glob(base + "/*")[:50]:
    print(f, os.path.getsize(f) if os.path.isfile(f) else "dir")
```