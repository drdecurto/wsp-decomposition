```python
import json, os
zoo = "$WSP_ROOT/wsp/zoo8b"
print(os.listdir(zoo))
info = json.load(open(os.path.join(zoo, "zoo_info.json"))) if os.path.exists(os.path.join(zoo,"zoo_info.json")) else None
print(type(info))
```