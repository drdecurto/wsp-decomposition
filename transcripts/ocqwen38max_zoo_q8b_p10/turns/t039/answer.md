```python
import json, pickle, numpy as np, os

work = "runs/ocqwen38max_zoo_q8b_p10/work"
sc = json.load(open(os.path.join(work, "consensus_svd_scalars.json")))
print("consensus_svd_scalars keys:", list(sc.keys())[:50] if isinstance(sc, dict) else type(sc))
if isinstance(sc, dict):
    for k, v in list(sc.items())[:30]:
        if isinstance(v, list):
            print(k, "list len", len(v), str(v[:8])[:200])
        elif isinstance(v, dict):
            print(k, "dict", {kk: vv for kk, vv in list(v.items())[:8]})
        else:
            print(k, v)
```