```python
# Save the consensus zoo-delta edit at strength alpha=4 (original + 4x mean LoRA delta) into the 8 chosen late-MLP tensors; then list saved tensors.
import torch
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
if cur:
    print("ABORT: edit already exists")
else:
    mds = None
    try:
        m = torch.load("mean_deltas_top8.pt", map_location="cpu")
        if isinstance(m, dict):
            mds = {k: (v.float() if torch.is_tensor(v) else torch.as_tensor(v).float()) for k, v in m.items()}
        print("md keys ok:", isinstance(mds, dict) and all(n in mds for n in names))
    except Exception as e:
        print("md load failed:", repr(e))
    if not (isinstance(mds, dict) and all(n in mds for n in names)):
        print("recomputing mean deltas from zoo adapters")
        ads = list(ADAPTERS)
        mds = {}
        for n in names:
            acc = None
            for ad in ads:
                d = adapter_delta(ad, n).float()
                acc = d if acc is None else acc + d
            mds[n] = acc / float(len(ads))
    for n in names:
        base = load(n).float()
        md = mds[n].float()
        print(n, "base_norm", round(float(base.norm()), 3), "md_norm", round(float(md.norm()), 3), "rel", round(float(md.norm()/base.norm()), 5))
        save_edit(n, base + 4.0 * md)
    print("edited now:", edited())
```