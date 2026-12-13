```python
# Find the work folder path relative to cwd
import os, glob
print(os.getcwd())
print(glob.glob('**/cc_opus55_zoo_v5_r8*', recursive=False)[:5], glob.glob('$WSP_ROOT/runs/*')[:20])
```