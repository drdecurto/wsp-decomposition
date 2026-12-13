The relative path doesn't resolve from the kernel's working directory, so I'll find the work folder another way.

```python
# Hypothesis: kernel cwd differs; locate the work folder via cwd, globals, or likely absolute paths
import os
print('cwd', os.getcwd())
cands=[v for k,v in globals().items() if isinstance(v,str) and 'work' in v][:20]
print('str globals with work:', cands)
for base in ['/work', os.getcwd(), '$WSP_ROOT']:
    for root in glob.glob(os.path.join(base,'**','cc_opus55_zoo_q8b_p10*'), recursive=False)+[base]:
        if os.path.isdir(root): print(root, sorted(os.listdir(root))[:40])
```