```python
# Find the work folder path relative to kernel cwd
import os, glob
print(os.getcwd())
print(glob.glob('**/cc_opus55_zoo_v5_r6*', recursive=False)[:5], glob.glob('$WSP_ROOT/**/cc_opus55_zoo_v5_r6', recursive=True)[:5] if False else '')
for p in ['$WSP_ROOT/runs/cc_opus55_zoo_v5_r6/work','$WSP_ROOT/wsp/runs/cc_opus55_zoo_v5_r6/work']:
    print(p, os.path.exists(p))
```