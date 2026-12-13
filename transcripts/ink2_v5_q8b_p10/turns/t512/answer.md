```python
import json, os
wd = '$WSP_ROOT/wsp/work'
print(open(wd + '/notes.md').read()[-3000:])
print('---FILES---')
for f in sorted(os.listdir(wd)):
    print(f, os.path.getsize(wd + '/' + f) if os.path.isfile(wd + '/' + f) else 'dir')
```