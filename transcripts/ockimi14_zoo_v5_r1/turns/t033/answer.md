```python
import os, glob
print('cwd', os.getcwd())
print('cwd files', os.listdir('.')[:50])
print('runs work exists', os.path.exists('runs/ockimi14_zoo_v5_r1/work'))
print('wsp work exists', os.path.exists('$WSP_ROOT/wsp/runs/ockimi14_zoo_v5_r1/work'))
```