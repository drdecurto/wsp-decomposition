The relative path no longer resolves from the kernel's current directory, so I'll locate the work folder before writing anything.

```python
# hypothesis: kernel cwd differs; locate the work folder absolutely
import os, glob
print(os.getcwd())
print(glob.glob('$WSP_ROOT/**/cc_opus55_zoo_v5_r8/work', recursive=False)[:5])
print([k for k in globals() if 'W' in k or 'work' in k.lower()][:20])
```