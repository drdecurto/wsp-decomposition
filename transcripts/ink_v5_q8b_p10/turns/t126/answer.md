```python
import torch, os, sys
sys.path.insert(0,"$WSP_ROOT/wsp")
from helpers import load, load_original, save_edit, edited, NAMES
name = "model.layers.30.mlp.gate_proj.weight"
orig = load_original(name)
print("shape:", orig.shape)
# apply edit
edit = orig.clone()
edit[:, :512] += 0.02
save_edit(name, edit)
print("saved edit; edited files:", os.listdir("$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/edited"))
```