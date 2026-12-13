```python
# Avoid full-file loads: use parameter names list and try load_original once
import json
base="$WSP_ROOT/models/Qwen3-8B"
wm=json.load(open(base+"/model.safetensors.index.json"))["weight_map"]
for name in edited():
    print(name, "->", wm.get(name))
```