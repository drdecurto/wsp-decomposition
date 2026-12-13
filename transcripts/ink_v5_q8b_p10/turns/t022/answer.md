```python
import torch, json, os, numpy as np
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
edited_dir = os.path.join(work,"edited")
os.makedirs(edited_dir, exist_ok=True)
# Load original layer 15 k_norm
orig = load("model.layers.15.self_attn.k_norm.weight")
# Make edit: scale by 1.1 (constant multiplier refused), so use add 0.1 * rand? 
# Instead add a small structured perturbation: increase values corresponding to first 512 dims
edit = orig.clone()
edit[:512] += 0.5  # arbitrary but targeted
save_edit("model.layers.15.self_attn.k_norm.weight", edit)
print("saved edit to k_norm layer 15")
# Save a backup of edit info
with open(os.path.join(work,"edit_info.json"),"w") as f: json.dump({"name":"model.layers.15.self_attn.k_norm.weight","perturb":"add 0.5 to first 512 dims","layer":15}, f)
```