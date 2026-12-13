```python
import json
from fractions import Fraction
rows=[json.loads(l) for l in open('gen_1.jsonl')]
print(len(rows))
# failure counts
from collections import Counter
print(Counter(r['failure'] for r in rows))
print(Counter((r['family'], r['failure']) for r in rows).most_common())
```