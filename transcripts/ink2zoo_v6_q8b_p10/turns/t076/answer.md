```python
import json
zoo = json.load(open("$WSP_ROOT/wsp/zoo8b/zoo.json"))
for k,v in zoo.items():
    print(k, "|", v.get("description","")[:300])
    print()
```