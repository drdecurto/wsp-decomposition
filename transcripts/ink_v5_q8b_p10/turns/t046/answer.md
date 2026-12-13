```python
# Confirm restored to original by comparing load
name = "model.layers.30.mlp.gate_proj.weight"
orig = load_original(name)
curr = load(name)
print("same as original?", torch.allclose(orig, curr))
print("norm diff mean:", (orig - curr).abs().mean().item())
# List current edited files
import os
ed = os.listdir("$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/edited")
print("edited files:", ed)
```

