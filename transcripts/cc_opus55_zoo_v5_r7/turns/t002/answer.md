```python
# Locate the work folder relative to the kernel cwd
import glob
print(os.getcwd())
print(glob.glob('**/cc_opus55_zoo_v5_r7*', recursive=False)[:5])
for p in ['$WSP_ROOT/runs/cc_opus55_zoo_v5_r7/work','$WSP_ROOT/wsp/runs/cc_opus55_zoo_v5_r7/work']:
    print(p, os.path.exists(p))
```