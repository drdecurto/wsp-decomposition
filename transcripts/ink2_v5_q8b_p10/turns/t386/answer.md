```python
import os
for root,dirs,files in os.walk('$WSP_ROOT', topdown=True):
    depth=root.count('/')
    if depth<=6:
        print(root, '->', dirs[:8])
    if root.count('/')>6: dirs[:]=[]
```