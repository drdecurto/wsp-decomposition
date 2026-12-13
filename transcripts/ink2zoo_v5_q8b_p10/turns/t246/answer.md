```python
# Find the actual work folder path
import os
for root in ["$WSP_ROOT", "$SCRATCH", "."]:
    if os.path.exists(root):
        print(root, os.listdir(root))
    else:
        print(root, "missing")
```