```python
# Hypothesis: zoo adapter seeds are near-orthogonal; averaging same-recipe adapters yields a higher-SNR edit.
# First, inspect adapter tensor names and delta norms per tensor.
import numpy as np, json, os
from safetensors import safe_open

ZOO = '$WSP_ROOT/wsp/zoo8b'
adapters = json.load(open(ZOO + '/zoo.json'))
print(list(adapters))
with safe_open(ZOO + '/v2_random.safetensors', 'pt') as f:
    keys = list(f.keys())
print(len(keys))
print(keys[:10])
```