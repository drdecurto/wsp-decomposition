```python
# Test safetensors read via numpy framework and check file magic
from safetensors import safe_open
f = "$WSP_ROOT/wsp/zoo8b/v2_mined.safetensors"
try:
    with safe_open(f, framework="np") as h:
        keys = list(h.keys())
        print("ok", len(keys), keys[:5])
except Exception as e:
    print("err:", e)
with open(f, "rb") as fh:
    print(fh.read(16))
```