```python
# Find the actual work folder path and inventory prior results + kernel variables
import os, glob
cands=[p for p in glob.glob('$WSP_ROOT/**/cc_opus55_zoo_v5_r7/work',recursive=False)]
print(os.getcwd(), cands)
for g in ['/work','work','../work']:
    print(g, os.path.isdir(g))
print([k for k in globals().keys() if not k.startswith('_')][:150])
```