

```python
# Reconstruct state after restart: read candidate/selection JSON files + current edit tensor stats.
import os, json, glob, numpy as np, torch
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
def jload(n): return json.load(open(os.path.join(WORK, n)))
for n in ["cand_v2_mined.json","cand_v4c_8b_s1.json","edit_top8mined.json","holdout1_groups.json","both1_ids.json"]:
    try:
        d = jload(n)
        if isinstance(d, dict) and len(str(d))<800:
            print("==",n,"=="); print(json.dumps(d)[:800]); print()
        else:
            print("==",n,"== len", len(d) if hasattr(d,'__len__') else '?', "type", type(d).__name__)
            print(str(d)[:300]); print()
    except Exception as e:
        print(n, "ERR", e)
print("== edited dir ==")
ed = os.path.join(WORK,"edited")
for f in sorted(os.listdir(ed)):
    print(f)
```