```python
# Check current working directory and stats.json
import os, json
print('cwd:', os.getcwd())
print(os.listdir('.'))
base = '$WSP_ROOT/wsp/practice_v2'
with open(base + '/stats.json') as f:
    print(f.read()[:3000])
```