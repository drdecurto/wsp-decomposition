```python
# Inspect deltas_v1.pkl structure (3.2GB) - load then print keys only.
import pickle, os, sys

path = "runs/ocqwen38max_zoo_q8b_p10/work/deltas_v1.pkl"
print("size GB:", os.path.getsize(path)/1e9)
with open(path, "rb") as f:
    dv = pickle.load(f)

print(type(dv))
if isinstance(dv, dict):
    keys = list(dv.keys())
    print("num keys:", len(keys))
    print("keys sample:", keys[:5])
    v = dv[keys[0]]
    print("value type:", type(v))
    if isinstance(v, dict):
        ks = list(v.keys())
        print("subkeys n:", len(ks), ks[:8])
        vv = v[ks[0]]
        if hasattr(vv, "shape"):
            print("leaf shape:", vv.shape, vv.dtype)
        else:
            print("leaf type:", type(vv))
```