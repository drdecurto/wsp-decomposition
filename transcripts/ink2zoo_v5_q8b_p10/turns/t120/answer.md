```python
# Explore filesystem layout and confirm work folder path
import os
base = '$WSP_ROOT'
for root, dirs, files in os.walk(base):
    depth = root.replace(base, '').count('/')
    if depth <= 2:
        print(root, '| dirs:', dirs[:8], '| files:', files[:8])
    if root == base:
        continue
    # don't descend too deep
    dirs[:] = dirs if depth < 2 else []
```