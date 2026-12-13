```python
# Review saved panel design and teacher-forced artifacts before allocating the four remaining passes.
import os, glob, json, numpy as np
print('\n'.join(sorted(os.path.basename(x) for x in glob.glob(work+'/*'))))
for d in sorted(glob.glob(work+'/fwd_*')):
    print('\n',d, os.listdir(d))
    mp=d+'/meta.json'
    if os.path.exists(mp): print(open(mp).read()[:3000])
for f in sorted(glob.glob(work+'/*.json')):
    print(f,open(f).read()[:500])
```