```python
import os
print(os.getcwd())
for root, dirs, files in os.walk('$WSP_ROOT'):
    if 'notes.md' in files:
        print(os.path.join(root, 'notes.md'))
    # limit depth
    if root.count('/') > 8:
        dirs[:] = []
```