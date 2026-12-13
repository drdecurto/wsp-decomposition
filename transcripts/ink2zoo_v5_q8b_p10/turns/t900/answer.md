```python
import os, json, glob, math
import numpy as np
zoo='$WSP_ROOT/wsp/zoo8b'
import torch
from safetensors import safe_open
f=safe_open(zoo+'/v2_mined.safetensors','pt')
keys=list(f.keys())
print(len(keys))
print(keys[:10])
```