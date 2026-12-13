```python
import os, glob, json
base = "$WSP_ROOT"
for root, dirs, files in os.walk(base):
    depth = root.replace(base, "").count(os.sep)
    if depth <= 2:
        print(root, "->", dirs[:10], files[:10])
```