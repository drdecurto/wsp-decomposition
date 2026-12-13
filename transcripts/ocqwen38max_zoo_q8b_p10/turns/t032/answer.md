```python
import os, json, pickle, numpy as np

work = "runs/ocqwen38max_zoo_q8b_p10/work"
for f in sorted(os.listdir(work)):
    p = os.path.join(work, f)
    if os.path.isfile(p):
        print(f, os.path.getsize(p))

# read small json files
for f in ["adapter_norms.json", "confirm_ids.json", "diag_ids.json", "diag_meta.json", "group_partition.json", "sweep_ids_dev.json", "consensus_svd_scalars.json"]:
    p = os.path.join(work, f)
    if os.path.exists(p) and os.path.getsize(p) < 200000:
        try:
            obj = json.load(open(p))
            print("\n==", f)
            if isinstance(obj, dict):
                for k, v in list(obj.items())[:20]:
                    if isinstance(v, (list, tuple)):
                        print(k, type(v), len(v), str(v[:10])[:300])
                    elif isinstance(v, dict):
                        print(k, dict(list(v.items())[:10]))
                    else:
                        print(k, v)
            elif isinstance(obj, list):
                print("list len", len(obj), str(obj[:5])[:500])
        except Exception as e:
            print(f, "load error", e)
```