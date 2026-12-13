```python
import os
print('cwd:', os.getcwd())
for p in ['runs', '$WSP_ROOT/wsp']:
    try:
        print(p, os.listdir(p))
    except Exception as e:
        print(p, 'ERR', e)
```