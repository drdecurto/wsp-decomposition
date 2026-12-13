```python
import os
wd = '$WSP_ROOT/runs/ink2_v5_q8b_p10/work'
print(open(wd + '/notes.md').read())
print('---FILES---')
for f in sorted(os.listdir(wd)):
    p = wd + '/' + f
    print(f, os.path.getsize(p) if os.path.isfile(p) else 'dir')
```