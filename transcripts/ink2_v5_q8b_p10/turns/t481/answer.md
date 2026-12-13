```python
# Inspect current state: notes, work dir, and previous generation results
import json, os, glob
os.chdir('runs/ink2_v5_q8b_p10/work')
print(open('notes.md').read()[-3000:])
print('=== files ===')
for f in sorted(glob.glob('*')):
    print(f, os.path.getsize(f))
```