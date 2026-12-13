```python
import json
zoo = json.load(open("$WSP_ROOT/wsp/zoo8b/zoo.json"))
print(json.dumps(zoo["v2_mined"], indent=1))
print(json.dumps(zoo["v4c_8b_s1"], indent=1))
```