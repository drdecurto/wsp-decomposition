```python
# Find the actual work folder path (cwd may differ)
import os, glob
print(os.getcwd())
c=[p for p in glob.glob('**/cc_opus55_mgsm_v5/work',recursive=True)][:5]
print(c)
print([k for k in globals().keys() if not k.startswith('_')][:80])
```