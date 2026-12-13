```python
import torch, pickle, os
work = "runs/ocqwen38max_zoo_q8b_p10/work"
deltas = pickle.load(open(os.path.join(work,"deltas_v1.pkl"),"rb"))
print("edited() currently:", edited())
for nm, D in deltas.items():
    W0 = load_original(nm)
    save_edit(nm, (W0 + D).to(W0.dtype))
    del W0
print("edited now:", len(edited()), "tensors")
```