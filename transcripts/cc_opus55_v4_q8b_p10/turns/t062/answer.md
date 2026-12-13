```python
# Find the actual work folder path (cwd may differ)
import os, glob
print(os.getcwd())
c=[p for p in glob.glob('$WSP_ROOT/**/cc_opus55_v4_q8b_p10/work', recursive=True)]
print(c[:5])
print([k for k in globals().keys() if k.isupper()][:40])
```