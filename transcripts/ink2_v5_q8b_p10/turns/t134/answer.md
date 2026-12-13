```python
import json, os
from collections import Counter, defaultdict
stats = json.load(open('$WSP_ROOT/wsp/practice_v2/stats.json'))
print(json.dumps(stats, indent=1)[:3000])
```