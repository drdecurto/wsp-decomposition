```python
import json, os
zoo='$WSP_ROOT/wsp/zoo8b'
info=json.load(open(zoo+'/zoo.json'))
print(type(info))
if isinstance(info, dict):
    for k,v in info.items():
        print(k, ':', json.dumps(v)[:300])
```