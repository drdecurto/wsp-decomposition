```python
# List likely base directories
import os
for p in ['$WSP_ROOT', '$WSP_ROOT/wsp', '$WSP_ROOT/runs']:
    print('---', p, os.path.exists(p))
    if os.path.exists(p):
        try: print(os.listdir(p)[:50])
        except Exception as e: print('err', e)
```