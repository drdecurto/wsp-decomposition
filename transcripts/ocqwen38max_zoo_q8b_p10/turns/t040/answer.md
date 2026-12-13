```python
# Inspect consensus_factors.pkl structure (106 MB) without printing large arrays.
import pickle, os, torch, numpy as np

path = "runs/ocqwen38max_zoo_q8b_p10/work/consensus_factors.pkl"
with open(path, "rb") as f:
    cf = pickle.load(f)

print(type(cf), len(cf) if hasattr(cf, "__len__") else "")
if isinstance(cf, dict):
    keys = list(cf.keys())
    print("num keys:", len(keys))
    print("first keys:", keys[:10])
    k0 = keys[0]
    v = cf[k0]
    print("value type:", type(v))
    if isinstance(v, dict):
        print("subkeys:", list(v.keys())[:20])
        for kk, vv in list(v.items())[:10]:
            if hasattr(vv, "shape"):
                print(" ", kk, tuple(vv.shape), vv.dtype)
            else:
                print(" ", kk, type(vv), str(vv)[:100])
    elif isinstance(v, (list, tuple)):
        print("len", len(v))
        for vv in v[:5]:
            if hasattr(vv, "shape"):
                print(" ", tuple(vv.shape), vv.dtype)
            else:
                print(" ", type(vv), str(vv)[:100])
    elif hasattr(v, "shape"):
        print("shape", v.shape, v.dtype)
```