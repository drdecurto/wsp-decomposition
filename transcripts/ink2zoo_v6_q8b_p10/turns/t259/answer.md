```python
import json, os, sys
ZOO="$WSP_ROOT/wsp/zoo8b"
print(os.path.exists(ZOO))
print(os.listdir(ZOO) if os.path.exists(ZOO) else None)
```