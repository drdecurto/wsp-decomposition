```python
import os, json
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
meta = json.load(open(W+"/fwd_2/meta.json"))
print(type(meta))
print(json.dumps(meta, indent=1)[:3000])
```