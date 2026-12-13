```python
# Huge limit, yet mmap of 174MB fails? Check fragmentation of resident memory and try numpy backend
import numpy as np
from safetensors import safe_open
with safe_open(zoo+"v2_random_s2.safetensors", framework="np") as f:
    keys = list(f.keys())
    A = f.get_tensor("base_model.model.model.layers.0.mlp.gate_proj.lora_A.weight")
    print(A.shape, A.dtype)
```