```python
# Locate the work folder (cwd differs); list contents
import os, glob
print(os.getcwd())
cands=[k for k,v in globals().items() if isinstance(v,str) and 'work' in v][:20]
print({k:globals()[k] for k in cands})
```