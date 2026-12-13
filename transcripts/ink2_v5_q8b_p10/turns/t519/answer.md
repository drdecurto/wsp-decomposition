```python
import os
wd = os.getcwd()
print(open(wd + '/notes.md').read())
print('---FILES---')
for f in sorted(os.listdir(wd)):
    p = wd + '/' + f
    print(f, os.path.getsize(p) if os.path.isfile(p) else 'dir')
```