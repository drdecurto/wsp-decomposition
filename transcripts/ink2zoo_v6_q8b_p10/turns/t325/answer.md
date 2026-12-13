```python
# Backup current edit, then rebuild at alpha=4 (new = cur + 3*md)
import shutil, os, torch
src = "edited"; dst = "edited_alpha1"
if not os.path.isdir(dst):
    shutil.copytree(src, dst)
    print("backed up", dst)
else:
    print("backup exists")
md = torch.load("mean_deltas_top8.pt", map_location="cpu")
keymap = {
    "model.layers.22.mlp.gate_proj.weight": "22.mlp.gate_proj",
    "model.layers.25.mlp.gate_proj.weight": "25.mlp.gate_proj",
    "model.layers.29.mlp.gate_proj.weight": "29.mlp.gate_proj",
    "model.layers.30.mlp.gate_proj.weight": "30.mlp.gate_proj",
    "model.layers.34.mlp.gate_proj.weight": "34.mlp.gate_proj",
    "model.layers.34.mlp.up_proj.weight": "34.mlp.up_proj",
    "model.layers.35.mlp.gate_proj.weight": "35.mlp.gate_proj",
    "model.layers.35.mlp.up_proj.weight": "35.mlp.up_proj",
}
for name, key in keymap.items():
    cur = load(name)
    new = cur + 3.0 * md[key].to(cur.dtype)
    save_edit(name, new)
    print("saved", name, tuple(new.shape))
print("edited():", edited())
```