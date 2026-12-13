```python
import os
for p in ["$WSP_ROOT",
          "$WSP_ROOT/models",
          "$WSP_ROOT/wsp",
          "$WSP_ROOT/wsp/practice_v2"]:
    print(p, os.path.exists(p), os.listdir(p) if os.path.exists(p) and os.path.isdir(p) else None)
```