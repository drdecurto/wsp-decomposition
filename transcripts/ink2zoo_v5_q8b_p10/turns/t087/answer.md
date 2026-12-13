```python
# Read zoo.json descriptions
import json
z = "$WSP_ROOT/wsp/zoo8b/zoo.json"
d = json.load(open(z))
print(type(d))
print(json.dumps(d, indent=1)[:3000])
```