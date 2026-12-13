```python
import json
zbase='$WSP_ROOT/wsp/zoo8b'
with open(zbase+'/zoo.json') as f:
    zoo=json.load(f)
print(json.dumps(zoo, indent=1)[:6000])
```