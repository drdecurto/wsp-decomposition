```python
# Locate the work folder (notes.md) under the scratch area
import os
found = []
for root, dirs, files in os.walk('$SCRATCH'):
    depth = root.count(os.sep)
    if depth > 8:
        dirs[:] = []
        continue
    if 'notes.md' in files:
        found.append(root)
        dirs[:] = []
print(found)
```