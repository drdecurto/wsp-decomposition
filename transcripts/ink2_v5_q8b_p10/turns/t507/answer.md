```python
# Estimate cost of a local Qwen3-8B forward in bf16: memory required
import os
base='$WSP_ROOT/models/Qwen3-8B'
tot=0
for f in os.listdir(base):
    if f.endswith('.safetensors'): tot += os.path.getsize(base+'/'+f)
print('GB on disk:', tot/1e9)
import psutil
print('RAM GB:', psutil.virtual_memory().total/1e9, 'avail:', psutil.virtual_memory().available/1e9)
```