```python
# Hypothesis: reconstruct session state from the meta/json files (notes.md is stale/truncated).
import json, os, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for f in ['probe_meta.json','pv_meta.json','pv2_meta.json','pv2b_meta.json','tf5_meta.json']:
    p=W+'/'+f
    if os.path.exists(p):
        d=json.load(open(p))
        print('==',f)
        print(json.dumps(d)[:1200])
```