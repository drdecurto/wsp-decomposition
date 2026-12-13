```python
import json, hashlib, os
for f in ['sweep_ids.json','sample_ids.json','sample_A.json','sample_C.json']:
    d=json.load(open(f))
    print(f, type(d), (len(d) if hasattr(d,'__len__') else d))
    if isinstance(d, list): print('  first:', d[:5])
```