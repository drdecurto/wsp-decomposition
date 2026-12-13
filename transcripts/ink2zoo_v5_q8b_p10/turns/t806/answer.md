```python
# Test whether safetensors opens at all now
from safetensors import safe_open
try:
    with safe_open('$WSP_ROOT/wsp/zoo8b/v2_random.safetensors', framework='np') as h:
        print('ok', len(list(h.keys())))
except Exception as e:
    print('err:', e)
```