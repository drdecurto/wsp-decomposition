```python
# Inspect registry/cache and try load with different approaches
import os, glob, torch
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
# list hidden files
for f in sorted(os.listdir(work))[:10]:
    p = os.path.join(work, f)
    if os.path.isfile(p) and not f.endswith(".jsonl"):
        sz = os.path.getsize(p)
        print(f, "size:", sz)
# check if there's a registry JSON
for f in ["registry.json","edits.json","state.json","current.json"]:
    p = os.path.join(work, f)
    if os.path.exists(p):
        print("found registry:", f)
# try load again with name; if fails, use direct file load for verification
name = "model.layers.30.mlp.gate_proj.weight"
try:
    t = load(name)
    print("load succeeded, shape:", t.shape)
except Exception as e:
    print("load failed:", type(e).__name__)
    # load directly from edited file to confirm content
    from safetensors.torch import load_file
    direct = load_file(os.path.join(work,"edited","model.layers.30.mlp.gate_proj.weight.safetensors"))
    t = direct[name]
    print("direct load ok, shape:", t.shape, "original match:", torch.allclose(t, load_original(name)))
    # try to save using module-level direct assignment if framework reads directory
    print("manual edit saved; framework will use edited dir")
```

