```python
# Find the work folder path relative to cwd
import os, glob
print(os.getcwd())
print(glob.glob('**/cc_opus55_zoo_v5_r2*', recursive=False)[:5], glob.glob('runs/*')[:10])
print([k for k in globals() if 'W' in k.upper() and 'DIR' in k.upper()])
```