```python
import os
for root in ["$WSP_ROOT/wsp", "."]:
    if os.path.isdir(root):
        print(root, os.listdir(root))
```