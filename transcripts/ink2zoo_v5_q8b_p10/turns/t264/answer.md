```python
# mmap fails. Check if safetensors can be opened directly with safetensors lib instead
import safetensors, safetensors.torch
print(safetensors.__version__)
from safetensors import safe_open
with safe_open("$WSP_ROOT/wsp/zoo8b/v2_random.safetensors", framework="pt") as f:
    keys = list(f.keys())
    print(len(keys), keys[:5])
```