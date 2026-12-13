```python
# Check zoo folder accessibility and sizes
import os
Z = '$WSP_ROOT/wsp/zoo8b'
try:
    for f in sorted(os.listdir(Z)):
        p = os.path.join(Z,f)
        try:
            print(f, os.stat(p).st_size)
        except Exception as e:
            print(f, 'stat err', e)
except Exception as e:
    print('listdir err', e)
```