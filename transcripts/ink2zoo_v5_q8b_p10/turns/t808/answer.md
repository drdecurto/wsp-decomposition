```python
# Test opening a small safetensors (practice tokenizer?) and adapter via torch path
import torch, os
try:
    from safetensors.torch import load_file
    sd = load_file('$WSP_ROOT/wsp/zoo8b/zoo.json')
except Exception as e:
    print('expected fail zoo.json', e)
try:
    from safetensors import safe_open
    with safe_open('$WSP_ROOT/wsp/zoo8b/v2_random.safetensors', framework='pt') as h:
        k = list(h.keys())[0]
        t = h.get_tensor(k)
        print('pt ok', k, t.shape)
except Exception as e:
    print('pt err:', e)
```