```python
# Find which split contains layer 30 gate_proj and restore original directly
import os, torch
from safetensors.torch import load_file
model_dir = "$WSP_ROOT/models/Qwen3-8B"
name = "model.layers.30.mlp.gate_proj.weight"
for i, fname in enumerate(sorted([f for f in os.listdir(model_dir) if f.endswith(".safetensors")]), 1):
    p = os.path.join(model_dir, fname)
    # load only keys to check quickly? load_file loads all; might be okay for 2GB
    # Instead use safetensors safe_open? Not available easily.
    pass
# Let's just load each split and check
for fname in sorted(os.listdir(model_dir)):
    if not fname.endswith(".safetensors"):
        continue
    p = os.path.join(model_dir, fname)
    # partial load by key? safetensors torch load_file loads whole.
    # Given 5 splits ~2GB each, and we have CPU, let's just load first split and check.
    try:
        tensors = load_file(p)
        if name in tensors:
            print("FOUND in", fname, "shape:", tensors[name].shape)
            orig_t = tensors[name].float()
            # save this as the edit (restoring original)
            from safetensors.torch import save_file
            # We need to use save_edit API to register with framework
            # But save_edit likely writes to edited/ folder with .safetensors
            # Let's manually write to work/edited directory with correct naming convention
            edited_path = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/edited/model.layers.30.mlp.gate_proj.weight.safetensors"
            save_file({name: orig_t}, edited_path)
            print("written original to edited path")
            # Also try to call drop_edit? Not needed if file is original.
            break
    except Exception as e:
        print("error loading", fname, e)
        break
```

