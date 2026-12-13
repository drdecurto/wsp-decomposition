```python
# Hypothesis: the work folder is relative to the kernel working directory rather than the dataset root; resolve it before writing artifacts.
import os, pathlib
print('cwd',os.getcwd())
print('cwd entries',os.listdir('.')[:30])
print('base entries',os.listdir(BASE))
print('relative work abs',os.path.abspath('runs/ockimi_zoo_v5_r5/work'))
print('existing run dirs',glob.glob('$SCRATCH/*/runs/ockimi_zoo_v5_r5/work')[:10])
print('edited now',edited())
```