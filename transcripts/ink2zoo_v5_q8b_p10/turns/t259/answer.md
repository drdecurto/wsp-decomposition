```python
# Per-layer delta norms for v2_mined, split by module
import torch, numpy as np
names = adapter_tensors("v2_mined")
layers = defaultdict if False else {}
for n in names:
    parts = n.split(".")
    li = int(parts[2])
    mod = ".".join(parts[3:])
    layers.setdefault(li, {})[mod] = adapter_delta(n).norm().item() if False else delta_norm("v2_mined", n)
print("layer " + " ".join(str(l) for l in range(36)))
for mod in ["self_attn.q_proj.weight","self_attn.k_proj.weight","self_attn.v_proj.weight","self_attn.o_proj.weight","mlp.gate_proj.weight","mlp.up_proj.weight","mlp.down_proj.weight"]:
    print(mod, " ".join(f"{layers[l][mod]:.2f}" for l in range(36)))
```