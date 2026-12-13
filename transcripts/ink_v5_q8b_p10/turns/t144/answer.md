```python
# Apply layer 15 self_attn k_norm targeted edit (small additive to first 512 dims)
name = "model.layers.15.self_attn.k_norm.weight"
orig = load_original(name)
edit = orig.clone()
edit[:512] += 0.1  # targeted, small
save_edit(name, edit)
print("saved edit for", name, "shape", edit.shape, "mean change", (edit[:512]-orig[:512]).mean().item())
# Check edited folder contents
import os
edited_dir = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/edited"
print("edited files:", os.listdir(edited_dir))
```