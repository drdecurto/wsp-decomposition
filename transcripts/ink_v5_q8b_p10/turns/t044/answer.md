```python
# Drop bad gate_proj edit and restore original weight state
from safetensors.torch import load_file, save_file
import torch, os, sys
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
# get original via load_original from the defined env? Not sure if available directly.
# Instead load from model folder directly.
model_dir = "$WSP_ROOT/models/Qwen3-8B"
# list safetensors files
files = sorted([f for f in os.listdir(model_dir) if f.endswith(".safetensors")])
print("model files:", files[:5])
# The edited file is saved in work/edited; we can copy original from model file
orig_path = [os.path.join(model_dir, f) for f in files][0]
# Actually there's one big file or split? Let's just read tensor name from edited info
with open(os.path.join(work,"edit_info.json")) as f:
    info = json.load(f)
print("edit info:", info)
name = info["name"]
print("edited tensor name:", name)
# Load original tensor using python torch
# Since load(name) is defined globally, try using it if available
try:
    orig_t = load_original(name)
    print("loaded original via load_original, shape:", orig_t.shape)
    save_edit(name, orig_t)
    print("saved original back to edited")
except Exception as e:
    print("load_original error:", e)
# Check edited files after save
edited_dir = os.path.join(work, "edited")
items = os.listdir(edited_dir)
print("edited after restore:", items)
```

