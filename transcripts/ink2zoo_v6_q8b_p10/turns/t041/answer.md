```python
# Read zoo adapter descriptions and info
import os
print('zoo:', os.listdir('$WSP_ROOT/wsp/zoo8b'))
import json
try:
    from zoo import ZOO_INFO, ADAPTERS
    print(ADAPTERS)
    for a, info in ZOO_INFO.items():
        print(a, '=>', info.get('description', ''))
except Exception as e:
    print('ERR', e)
```