```python
# Load fwd_2 meta and inspect teacher-forced arrays
import numpy as np, json, os
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
meta = json.load(open(work+'/fwd_2/meta.json'))
print(json.dumps(meta, indent=1)[:2000])
```