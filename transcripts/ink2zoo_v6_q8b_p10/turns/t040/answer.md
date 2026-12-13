```python
import json
from collections import Counter
rows = [json.loads(l) for l in open('gen_1.jsonl')]
print(len(rows), 'correct:', sum(r['correct'] for r in rows)/len(rows))
print(Counter(r['failure'] for r in rows))
print(Counter((r['view'], r['failure']) for r in rows if r['failure']).most_common())
print('mean tokens', sum(r['completion_tokens'] for r in rows)/len(rows))
```