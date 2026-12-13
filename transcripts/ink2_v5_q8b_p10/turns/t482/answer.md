```python
# Check cwd and locate work dir
import os
print(os.getcwd())
for root in ['.', '$WSP_ROOT/wsp']:
    try:
        print(root, os.listdir(root))
    except Exception as e:
        print(root, 'ERR', e)
```