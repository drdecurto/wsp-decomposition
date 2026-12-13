```python
# Locate the work folder: path is relative to a different cwd
import os, glob
print(os.getcwd())
print([k for k in globals() if k.isupper()][:40])
print(glob.glob('$WSP_ROOT/**/cc_opus55_v5_q8b_p10/work', recursive=True)[:5])
```