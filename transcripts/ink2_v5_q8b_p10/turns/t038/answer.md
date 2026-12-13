```python
# Inspect practice data stats and work folder
import json, os
base = '$WSP_ROOT/wsp/practice_v2'
work = '$WSP_ROOT/runs/ink2_v5_q8b_p10/work'
print(os.listdir(base))
print('work:', os.listdir(work) if os.path.exists(work) else 'MISSING')
with open(base + '/stats.json') as f:
    print(f.read()[:3000])
```