```python
import json, torch
import numpy as np
for f in ['sweep_ids.json','sample_ids.json','sample_A.json','sample_C.json','tensor_names.json']:
    try:
        d = json.load(open(f))
        s = json.dumps(d)
        print(f, type(d).__name__, s[:600])
    except Exception as e:
        print(f, 'ERR', e)
```