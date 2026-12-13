```python
# Check gen_1 provenance and compare with any paired file
import os, json
print([f for f in os.listdir('.') if f.startswith('gen_1')])
rows = [json.loads(l) for l in open('gen_1.jsonl')]
import collections
print(rows[0]['id'], rows[0].get('family'), rows[0].get('view'), rows[0].get('correct'))
# view distribution
print(collections.Counter(r['view'] for r in rows))
print(collections.Counter(r['family'] for r in rows))
```