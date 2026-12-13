```python
# Find the work folder path (cwd differs) and inspect state
import os, glob
print(os.getcwd())
cands=[p for p in glob.glob('**/work', recursive=False)]+glob.glob('$WSP_ROOT/**/cc_opus55_v5b_q8b_p10/work', recursive=True)[:3]
print(cands)
print([k for k in globals().keys() if not k.startswith('_')][-50:])
```