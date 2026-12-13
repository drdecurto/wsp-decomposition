```python
import json, re, collections
rows=[json.loads(l) for l in open('gen_3_edited.jsonl')]
print(len(rows))
inv=[r for r in rows if r.get('failure')=='invalid_json' or (r.get('failure_modes') and 'invalid_json' in r.get('failure_modes'))]
print('keys', list(rows[0].keys()))
```