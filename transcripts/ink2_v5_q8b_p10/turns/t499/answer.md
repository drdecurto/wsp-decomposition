```python
# Environment setup: check architecture and if a reference implementation is feasible to use for one-off checks
import torch, safetensors, os, json
base='$WSP_ROOT/models/Qwen3-8B'
print(os.listdir(base))
print(open(base+'/config.json').read()[:800])
```