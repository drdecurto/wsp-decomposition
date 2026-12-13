```python
# Check state dict structure: list tensor names for layer 0 and final
from safetensors import safe_open
import os, json
base='$WSP_ROOT/models/Qwen3-8B'
idx=json.load(open(base+'/model.safetensors.index.json'))
names=list(idx['weight_map'].keys())
print(len(names))
for n in sorted(names):
    if '.0.' in n or 'norm.weight' in n or 'model.norm' in n: print(n)
```