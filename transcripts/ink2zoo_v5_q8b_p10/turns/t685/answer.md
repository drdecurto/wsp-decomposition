```python
# Try reading zoo safetensors directly
from safetensors import safe_open
import glob
f = "$WSP_ROOT/wsp/zoo8b/v2_mined.safetensors"
try:
    with safe_open(f, framework="pt") as h:
        keys = list(h.keys())
        print(len(keys), keys[:10])
        t = h.get_tensor(keys[0])
        print(t.shape, t.dtype)
except Exception as e:
    print("err:", e)
```