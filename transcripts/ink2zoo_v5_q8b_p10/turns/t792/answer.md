```python
# Look at zoo.json descriptions and adapter norms summary
import json
Z = '$WSP_ROOT/wsp/zoo8b'
with open(Z+'/zoo.json') as f: zoo = json.load(f)
print(type(zoo))
print(json.dumps(zoo, indent=1)[:3000])
```