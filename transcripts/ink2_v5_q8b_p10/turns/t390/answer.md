```python
import json
meta=json.load(open('fwd_2/meta.json'))
print(type(meta), list(meta)[:10] if isinstance(meta,dict) else len(meta))
print(str(meta)[:1500])
```