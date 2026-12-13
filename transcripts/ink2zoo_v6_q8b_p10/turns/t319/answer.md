```python
# Inspect deltas with safetensors lazy loading and minimal memory
import torch, json
from safetensors.torch import load_file
import os
base="$WSP_ROOT/models/Qwen3-8B"
wm=json.load(open(base+"/model.safetensors.index.json"))["weight_map"]
def get(name):
    return load_file(base+"/"+wm[name], device="cpu")[name]
name="model.layers.22.mlp.gate_proj.weight"
orig=get(name).float()
cur=load(name).float()
d=cur-orig
m=md["22.mlp.gate_proj"]
print("d norm", d.norm(), "m norm", m.norm(), "cos", torch.nn.functional.cosine_similarity(d.flatten(), m.flatten(), dim=0))
print("a", (d*m).sum()/(m*m).sum(), "res", (d-((d*m).sum()/(m*m).sum())*m).norm())
del orig,cur,d
```