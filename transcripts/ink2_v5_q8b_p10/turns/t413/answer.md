```python
# Re-orient: stats.json and failure breakdown by family/view after my earlier filtering
import json, collections, os
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
print(open('$WSP_ROOT/wsp/practice_v2/stats.json').read()[:2000])
```