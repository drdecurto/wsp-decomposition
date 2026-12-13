```python
import pickle, torch, numpy as np
cf = pickle.load(open("runs/ocqwen38max_zoo_q8b_p10/work/consensus_factors.pkl","rb"))
print("all keys:", sorted(cf.keys()))

# For one tensor, compare consensus factor norm to adapter deltas
name = "model.layers.35.mlp.gate_proj.weight"
d = cf[name]
S, L, Vt = d["S"], d["L"], d["Vt"]
print("S:", S)
D8 = (L * S.unsqueeze(0)) @ Vt
print("D8 norm", float(D8.norm()), "rel", float(D8.norm()/load_original(name).norm()))

# adapter delta norms for this tensor
import itertools
tot = 0
for a in ADAPTERS:
    try:
        delta = adapter_delta(a, name)
        n = float(delta.norm())
        rel = n / float(load_original(name).norm())
        print(a, "delta norm", n, "rel", rel)
        tot += 1
        del delta
    except Exception as e:
        print(a, "err", e)
```