```python
import json
from collections import Counter, defaultdict
rows = [json.loads(l) for l in open('gen_1.jsonl')]
print(len(rows), list(rows[0].keys()))
print(json.dumps(rows[0], indent=1)[:1500])
```