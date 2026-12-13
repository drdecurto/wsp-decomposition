```python
# Save original tensor manually to edited folder with consistent key naming, then test with load via work-around
import torch, os
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
name = "model.layers.30.mlp.gate_proj.weight"
orig_path = "$WSP_ROOT/models/Qwen3-8B/model-00004-of-00005.safetensors"
# load from split
from safetensors.torch import load_file
tensors = load_file(orig_path)
t = tensors[name].float()
# save to edited folder exactly as framework expects (maybe with .safetensors extension and proper key)
from safetensors.torch import save_file
edited_path = os.path.join(work, "edited", "model.layers.30.mlp.gate_proj.weight.safetensors")
save_file({name: t}, edited_path)
print("saved to", edited_path)
# Update edit_info30 or create entry to indicate original saved
with open(os.path.join(work,"edit_info30.json"),"w") as f:
    import json
    json.dump({"name":name,"method":"restored_original","layer":30,"status":"original"}, f)
print("edit info updated")
# Try calling save_edit if it references file directly
try:
    # save_edit might expect tensor, try passing tensor
    save_edit(name, t)
    print("save_edit succeeded")
    curr = load(name)
    print("load after save_edit ok, shape:", curr.shape)
except Exception as e:
    print("save_edit error:", type(e).__name__, str(e)[:200])
```

