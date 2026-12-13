```python
# Find work folder path (cwd may differ)
import os
print(os.getcwd())
cands=[p for p in ['/work','work','./work'] if os.path.exists(p)]
print(cands)
for k,v in list(globals().items()):
    if isinstance(v,str) and 'work' in v and len(v)<200: print(k,v)
```