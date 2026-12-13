```python
import json, re
from collections import Counter, defaultdict
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
stats = json.load(open("$WSP_ROOT/wsp/practice_v2/stats.json"))
print(json.dumps(stats, indent=1)[:2000])
```