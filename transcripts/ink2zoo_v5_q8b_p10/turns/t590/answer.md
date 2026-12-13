```python
from safetensors import safe_open
try:
    with safe_open('$WSP_ROOT/wsp/zoo8b/v2_mined.safetensors', framework='pt') as f:
        keys = list(f.keys())
        print(len(keys), keys[:6])
except Exception as e:
    print('err', e)
```