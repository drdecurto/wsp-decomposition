Let me analyze the previous generation output (512 problems) to understand failure modes.```python
import json, collections
rows = [json.loads(l) for l in open('gen_1.jsonl')]
print(collections.Counter(r['failure'] for r in rows if not r['correct']))
print('correct:', sum(r['correct'] for r in rows), '/', len(rows))
print(collections.Counter((r['language'], r['failure']) for r in rows if not r['correct']).most_common(20))
```