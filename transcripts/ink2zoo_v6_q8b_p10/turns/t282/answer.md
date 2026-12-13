```python
import os
print("cwd:", os.getcwd())
for base in ["$WSP_ROOT", "$WSP_ROOT/wsp", os.getcwd()]:
    print("base", base, os.path.isdir(base))
    if os.path.isdir(base):
        print(" ", os.listdir(base)[:20])
```