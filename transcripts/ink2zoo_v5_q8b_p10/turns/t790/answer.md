```python
# Check practice data stats and .kq folder contents
import json, os
P = '$WSP_ROOT/wsp/practice_v2'
print(os.listdir(P))
with open(P+'/stats.json') as f: stats = json.load(f)
print(str(stats)[:2000])
```