```python
# Locate work folder: cwd may differ
import os, glob
print(os.getcwd())
print(glob.glob('**/cc_opus55_v5b_q8b_p10*', recursive=False)[:5])
print([p for p in glob.glob('$WSP_ROOT/**/cc_opus55_v5b_q8b_p10', recursive=True)][:5])
```