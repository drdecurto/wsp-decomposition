```python
import os, torch
work = os.path.abspath(".")
print("cwd", work)
# list files with gate in name
files = [f for f in os.listdir(".") if "gate" in f or f.endswith(".safetensors") or f.endswith(".json")]
print("files in cwd:", files[:20])
# try save again with correct call
w0 = load_original("model.layers.30.mlp.gate_proj.weight")
w = w0.clone()
w[:, :512] += 0.02
save_edit("model.layers.30.mlp.gate_proj.weight", w)
print("save_edit returned")
# check edited list
ed = edited()
names = [e["id"] for e in ed] if ed else []
print("edited names contain gate?", any("gate_proj" in n for n in names))
# try load again
try:
    w2 = load("model.layers.30.mlp.gate_proj.weight")
    print("load succeeded, diff max", (w2-w0).abs().max().item())
except Exception as e:
    print("load failed", e)
```