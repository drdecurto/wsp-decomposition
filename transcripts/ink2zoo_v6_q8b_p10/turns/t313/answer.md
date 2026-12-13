```python
# Inspect helper data and zoo info
import numpy as np, json, os
for f in ["tensor_stats.npy","consensus_meannorms.npy","consensus_sumnorms.npy","v4_meannorms.npy","v4_sumnorms.npy"]:
    try:
        a = np.load(f, allow_pickle=True)
        print(f, a.shape if hasattr(a,'shape') else type(a), a.dtype if hasattr(a,'dtype') else None)
        if a.dtype == object and a.shape == ():
            d = a.item()
            print(" sample keys:", list(d)[:10] if isinstance(d, dict) else type(d))
    except Exception as e:
        print(f, "ERR", e)
for f in ["sample_ids.json","sweep_ids.json","sample_A.json","sample_C.json","tensor_names.json"]:
    if os.path.exists(f):
        d = json.load(open(f))
        print("===", f, type(d), (len(d) if hasattr(d,'__len__') else ''))
        print(str(d)[:500])
print("ADAPTERS", ADAPTERS)
print("ZOO_INFO keys", list(ZOO_INFO))
```