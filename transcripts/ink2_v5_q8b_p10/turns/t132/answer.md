```python
import json
meta = json.load(open('fwd_2/meta.json'))
print(json.dumps(meta, indent=1)[:3000])
```