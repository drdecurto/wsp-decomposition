```python
import pickle, torch
dv = pickle.load(open("runs/ocqwen38max_zoo_q8b_p10/work/deltas_v1.pkl","rb"))
print(sorted(dv.keys()))
for k in sorted(dv.keys()):
    t = dv[k]
    orig = load_original(k)
    print(k, tuple(t.shape), "norm", float(t.norm()), "rel", float(t.norm()/orig.norm()), "max", float(t.abs().max()))
```