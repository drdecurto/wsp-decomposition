```python
# List work folder contents to see saved files and notes
import os, json
wd = '$WSP_ROOT/wsp'
# find the actual work dir
base = '/'
cand = '$WSP_ROOT/wsp'
for root, dirs, files in os.walk('$SCRATCH'):
    if 'notes.md' in files:
        print('found notes at', root)
        print('files:', sorted(os.listdir(root)))
        break
    # limit depth
    break
```