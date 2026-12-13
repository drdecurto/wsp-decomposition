```python
import os, json
ZOO = '$WSP_ROOT/wsp/zoo8b'
print(os.listdir(ZOO))
p = ZOO + '/zoo.json'
if os.path.exists(p):
    z = json.load(open(p))
    print(type(z))
    if isinstance(z, dict):
        for k, v in list(z.items()):
            print(k, '=>', (v.get('description') if isinstance(v, dict) else v))
```