```python
# Locate the persistent work directory and inspect its state without assuming the kernel's working directory.
import os, glob
print('cwd',os.getcwd())
print('cwd files',os.listdir('.')[:30])
for p in ['$WSP_ROOT/runs/ockimi14_zoo_v5_r2/work','$WSP_ROOT/wsp/runs/ockimi14_zoo_v5_r2/work','runs/ockimi14_zoo_v5_r2/work']:
 print(p, os.path.exists(p))
print('work matches',glob.glob('$WSP_ROOT/**/ockimi14_zoo_v5_r2',recursive=False))
print('globals', [x for x in ['NAMES','CONFIG','ADAPTERS','ZOO_INFO','load','edited'] if x in globals()])
```