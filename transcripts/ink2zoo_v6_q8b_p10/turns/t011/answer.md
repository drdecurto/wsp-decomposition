```python
import numpy as np, json, os
import safetensors.torch as st
zbase='$WSP_ROOT/wsp/zoo8b'
# inspect one adapter
import torch
f=st.load_file(zbase+'/v2_random.safetensors')
names=list(f.keys())
print(len(names))
print(names[:10])
print({k: tuple(v.shape) for k,v in list(f.items())[:4]})
```