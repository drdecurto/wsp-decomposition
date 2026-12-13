I need the correct paths, not assumptions. Checking the environment.```python
import os, glob
for p in [".", "$WSP_ROOT", "$WSP_ROOT/wsp"]:
    print(p, os.path.exists(p), os.listdir(p)[:20] if os.path.exists(p) and os.path.isdir(p) else "")
```