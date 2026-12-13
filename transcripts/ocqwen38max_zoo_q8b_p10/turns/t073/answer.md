```python
# Hypothesis: previous code created nested work/runs paths; locate json files exactly.
import os
base="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
for root,dirs,files in os.walk(base):
    if ".kq" in root: continue
    for f in files:
        p=os.path.join(root,f)
        print(p.replace("$WSP_ROOT/wsp/",""), os.path.getsize(p))
```