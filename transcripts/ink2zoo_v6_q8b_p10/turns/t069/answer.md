```python
import json
zoo = json.load(open("$WSP_ROOT/wsp/zoo8b/zoo.json"))
print(type(zoo), list(zoo.keys()) if isinstance(zoo, dict) else len(zoo))
if isinstance(zoo, dict):
    for k,v in zoo.items():
        print(k, ":", str(v)[:200])
```