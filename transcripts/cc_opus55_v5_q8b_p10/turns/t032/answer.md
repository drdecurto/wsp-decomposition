```python
# Locate work folder: check cwd and candidate paths
import os, glob
print(os.getcwd())
print([k for k in globals().keys() if not k.startswith('_')][:80])
print(glob.glob('$WSP_ROOT/**/cc_opus55_v5_q8b_p10*', recursive=False)[:5])
```