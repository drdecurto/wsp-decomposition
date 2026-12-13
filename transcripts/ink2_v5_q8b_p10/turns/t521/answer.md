```python
import os, json
import numpy as np
wd = os.getcwd()
meta = json.load(open(wd + '/fwd_2/meta.json'))
print(json.dumps(meta, indent=1)[:3000])
```