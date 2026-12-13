Let me check the practice stats and zoo info.```python
import json, os
stats_path = '$WSP_ROOT/wsp/practice_v2/stats.json'
try:
    print(open(stats_path).read()[:2000])
except Exception as e:
    print('err', e)
```