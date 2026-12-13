```python
# Locate work dir (cwd may differ); inspect state
import os, glob
print(os.getcwd())
cands=[p for p in ['/work','work','../work'] if os.path.isdir(p)]+glob.glob('$WSP_ROOT/**/cc_opus55_zoo_v5_q8b_p10/work',recursive=False)
print(cands)
for k in ['W','WORK','work_dir','WD']:
    if k in globals(): print(k, globals()[k])
```