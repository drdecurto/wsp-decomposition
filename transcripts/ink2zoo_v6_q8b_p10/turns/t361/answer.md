```python
# Rebuild the consensus edit at alpha=4 (original + 4x mean LoRA delta) for the 8 chosen late-MLP tensors and save it.
import torch
m = torch.load("mean_deltas_top8.pt", map_location="cpu")
names = ["model.layers.22.mlp.gate_proj.weight",
         "model.layers.25.mlp.gate_proj.weight",
         "model.layers.29.mlp.gate_proj.weight",
         "model.layers.30.mlp.gate_proj.weight",
         "model.layers.34.mlp.gate_proj.weight",
         "model.layers.35.mlp.gate_proj.weight",
         "model.layers.34.mlp.up_proj.weight",
         "model.layers.35.mlp.up_proj.weight"]
cur = list(edited()) if callable(edited) else []
print("current edited:", cur)
if isinstance(m, dict):
    mds = {k: (v if torch.is_tensor(v) else torch.as_tensor(v)) for k, v in m.items()}
    print("keys:", list(mds.keys()))
    missing = [n for n in names if n not in mds]
    print("missing:", missing)
    mult = 4.0 if not cur else 3.0  # load(n) returns original when no edit is saved
    if not missing:
        for n in names:
            cur_t = load(n)
            print(n, "cur norm", float(cur_t.norm()), "md norm", float(mds[n].norm()))
            save_edit(n, cur_t + mult * mds[n])
        print("edited now:", edited())
    else:
        print("ABORT: missing md tensors")
else:
    print("unexpected format", type(m))
```