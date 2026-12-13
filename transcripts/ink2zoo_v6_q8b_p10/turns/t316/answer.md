```python
# Compare current edit norms vs mean_deltas and try reading original tensor via safe_open
import torch, os, numpy as np
from safetensors import safe_open
base = "$WSP_ROOT/models/Qwen3-8B"
print(os.listdir(base))
# current edit norms
for name in edited():
    t = load(name).float()
    d = t  # need original; first check edit norm itself via difference later
    key = name.replace("model.layers.","").replace(".weight","")
    m = md[key]
    print(key, "edit_tensor_norm=%.3f meandelta_norm=%.3f ratio=%.3f" % (t.norm(), m.norm(), t.norm()/m.norm()))
    del t
```