```python
import os, json
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
for root, dirs, files in os.walk(W+"/fwd_2"):
    print(root, files[:20])
print(open(W+"/tf_items.json").read()[:500])
```