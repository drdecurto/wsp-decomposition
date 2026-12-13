```python
# Locate work folder (cwd differs), then recover pass 8/9 results
import os, json, glob
cands=glob.glob('$WSP_ROOT/**/cc_opus55_zoo_v5_r7/work',recursive=True)[:3]
print(os.getcwd(), cands, [k for k in globals() if 'W' in k or 'work' in k.lower()][:20])
```