```python
# Properly register original via save_edit API
import torch, os
name = "model.layers.30.mlp.gate_proj.weight"
orig_t = load_original(name)
# Drop old edit to clear metadata
try:
    drop_edit(name)
    print("dropped old edit")
except Exception as e:
    print("drop error:", e)
# Save original back
save_edit(name, orig_t)
print("saved original to edit framework")
# Verify load works
curr = load(name)
print("load ok, shape:", curr.shape, "same?", torch.allclose(orig_t, curr))
# Check edited folder contents
ed = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/edited"
print("edited contents:", os.listdir(ed))
```

