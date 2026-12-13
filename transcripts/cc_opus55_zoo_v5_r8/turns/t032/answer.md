```python
# Hypothesis: the work dir is at an absolute path; find it via cwd / globals
import os
print(os.getcwd())
print([k for k in globals().keys() if not k.startswith('_') and k not in ('In','Out')][:150])
for c in ['/work','work','../work']:
    print(c, os.path.exists(c))
```