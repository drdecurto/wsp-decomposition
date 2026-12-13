```python
import os, sys
base = "$WSP_ROOT/wsp"
for root, dirs, files in os.walk(base):
    if "helpers" in files or "helpers.py" in files:
        print("found helpers at:", root)
    if "load" in files and "original" in str(files):
        pass
# list top-level python files
print("python files at base:", [f for f in os.listdir(base) if f.endswith(".py")])
# check for module with load
for f in os.listdir(base):
    if f.endswith(".py") and "load" in f:
        print("candidate:", f)
```