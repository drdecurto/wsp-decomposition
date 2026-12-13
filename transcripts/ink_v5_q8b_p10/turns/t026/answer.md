```python
import torch, os, json
work="$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
orig = load("model.layers.30.mlp.down_proj.weight")
edit = orig.clone()
edit[:1024] += 0.3
save_edit("model.layers.30.mlp.down_proj.weight", edit)
with open(os.path.join(work,"edit_info30.json"),"w") as f: json.dump({"name":"model.layers.30.mlp.down_proj.weight","method":"add 0.3 to first 1024 dims"}, f)
print("saved layer 30 mlp down edit")
```