```python
# Locate the work folder (relative path failed): check cwd and search for notes.md
import os, glob
print(os.getcwd())
c=[p for p in glob.glob('$WSP_ROOT/**/cc_opus55_zoo_v5_r8/work',recursive=False)]
print(c)
for k in ['W','WORK','work','WD']:
    if k in globals(): print(k, globals()[k])
```