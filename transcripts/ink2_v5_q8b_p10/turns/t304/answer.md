```python
import os
for root,dirs,files in os.walk('$WSP_ROOT'):
    if 'notes.md' in files:
        print(root)
        break
    dirs[:] = [d for d in dirs if not d.startswith('.')]
```