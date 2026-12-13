```python
import json
from collections import Counter
rows = [json.loads(l) for l in open('gen_1.jsonl')]
print(Counter(r['failure'] for r in rows))
print(Counter((r['family'], r['failure']) for r in rows).most_common())
```