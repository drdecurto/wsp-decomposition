```python
# Inspect fwd_2 outputs and sample ids / tf items
import os, json, numpy as np
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
print(os.listdir(os.path.join(wd, 'fwd_2')))
meta = json.load(open(os.path.join(wd, 'fwd_2', 'meta.json')))
print({k: (v if not isinstance(v, list) else (v[:5], len(v))) for k, v in meta.items()})
```