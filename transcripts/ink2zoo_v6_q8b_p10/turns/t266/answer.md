```python
import torch, os, json, time
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
t0=time.time()
import glob, safetensors
from safetensors.torch import load_file
# ADAPTERS defined? try
print("ADAPTERS" in globals(), "ZOO_INFO" in globals(), "adapter_delta" in globals())
```