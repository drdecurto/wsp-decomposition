```python
import json, math
import torch
from safetensors import safe_open
import os
base = '$WSP_ROOT/models/Qwen3-8B'
print(os.listdir(base))
import json as j
print(j.load(open(os.path.join(base,'config.json'))))
```