```python
import torch, pickle, os
work = "runs/ocqwen38max_zoo_q8b_p10/work"
deltas = pickle.load(open(os.path.join(work,"deltas_v1.pkl"),"rb"))
# keep only 8 tensors (drop the rest from saved edits)
keep = ["model.layers.35.mlp.gate_proj.weight",
        "model.layers.35.mlp.up_proj.weight",
        "model.layers.34.mlp.up_proj.weight",
        "model.layers.30.mlp.gate_proj.weight",
        "model.layers.34.mlp.gate_proj.weight",
        "model.layers.29.mlp.gate_proj.weight",
        "model.layers.32.mlp.up_proj.weight",
        "model.layers.30.mlp.up_proj.weight"]
for nm in list(edited()):
    if nm not in keep:
        drop_edit(nm)
for nm in keep:
    W0 = load_original(nm)
    save_edit(nm, (W0 + deltas[nm]).to(W0.dtype))
    del W0
print("edited:", len(edited()))
for nm in edited(): print(" ", nm)
```