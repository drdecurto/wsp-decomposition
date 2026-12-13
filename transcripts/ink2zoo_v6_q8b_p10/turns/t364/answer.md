```python
# Save consensus edit: original + 4x mean zoo-delta for the 8 late-MLP tensors; then report saved tensors.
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
    print("ABORT: an edit already exists; not double-applying")
else:
    mds = None
    try:
        m = torch.load("mean_deltas_top8.pt", map_location="cpu")
        if isinstance(m, dict):
            mds = {k: (v.float() if torch.is_tensor(v) else torch.as_tensor(v).float()) for k, v in m.items()}
        print("md keys:", list(mds) if isinstance(mds, dict) else type(m))
    except Exception as e:
        print("md load failed:", repr(e))
        mds = None
    if (not isinstance(mds, dict)) or any(n not in mds for n in names):
        print("computing mean deltas from zoo adapters instead")
        ads = list(globals().get("ADAPTERS"))
        mds = {}
        for n in names:
            acc = None
            for ad in ads:
                d = adapter_delta(ad, n).float()
                acc = d if acc is None else acc + d
            mds[n] = acc / float(len(ads))
            del acc
    for n in names:
        base = load(n).float()
        md = mds[n].float()
        print(n, "base_norm", round(float(base.norm()), 3), "md_norm", round(float(md.norm()), 3))
        save_edit(n, base + 4.0 * md)
    print("edited now:", edited())
```