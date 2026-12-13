```python
import json
ZOO="$WSP_ROOT/wsp/zoo8b"
z=json.load(open(os.path.join(ZOO,"zoo.json")))
print(type(z), list(z.keys()) if isinstance(z,dict) else len(z))
if isinstance(z,dict):
    for k,v in list(z.items()):
        print(k, json.dumps(v)[:300])
```