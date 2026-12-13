```python
# Locate work folder relative to cwd
import os, glob
print(os.getcwd())
print(glob.glob('**/cc_opus55_zoo_v5_q8b_p10*', recursive=False)[:5], glob.glob('runs/*')[:5], glob.glob('../runs/*')[:5])
```