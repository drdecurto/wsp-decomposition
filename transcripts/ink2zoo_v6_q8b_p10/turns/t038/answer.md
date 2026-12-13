```python
import os, json
print('work:', os.listdir('.'))
P = '$WSP_ROOT/wsp/practice_v2'
print('practice:', os.listdir(P))
print(open(P + '/stats.json').read()[:3000])
```