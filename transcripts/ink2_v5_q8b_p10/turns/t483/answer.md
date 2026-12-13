```python
# We're already in the work dir; read notes and check files
import json, os, glob
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
print(open('notes.md').read()[-3500:])
print('=== files ===')
for f in sorted(glob.glob('*')):
    print(f, os.path.getsize(f))
```