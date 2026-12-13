```python
# Locate the actual writable work directory and verify saved sample files before spending a forward pass.
import os
for p in ['$WSP_ROOT/runs/ockimi_zoo_v5_r6/work','runs/ockimi_zoo_v5_r6/work','$WSP_ROOT/models/runs/ockimi_zoo_v5_r6/work']:
    print(p,os.path.exists(p),os.path.realpath(p),os.listdir(p)[:5] if os.path.isdir(p) else '')
print('cwd',os.getcwd())
print('load module',load.__module__ if hasattr(load,'__module__') else type(load))
print('edited',edited())
```
