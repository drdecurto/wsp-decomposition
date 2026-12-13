```python
import os
base = '$WSP_ROOT'
for root, dirs, files in os.walk(base):
    depth = root.replace(base, '').count('/')
    if depth <= 2:
        print(root, '->', dirs[:10])
    if depth > 2:
        dirs[:] = []
```