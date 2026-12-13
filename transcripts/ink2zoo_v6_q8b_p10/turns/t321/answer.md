```python
# Inspect dtypes/sizes of individual tensors in file 3 header without loading
import json
from safetensors import safe_open
for f in ["model-00003-of-00005.safetensors","model-00004-of-00005.safetensors"]:
    with safe_open(f"$WSP_ROOT/models/Qwen3-8B/{f}", framework="pt") as sf:
        keys = list(sf.keys())
        print(f, "tensors", len(keys))
        for name in edited():
            if name in keys:
                sl = sf.get_slice(name)
                print(name, sl.get_shape(), sl.get_dtype())
```