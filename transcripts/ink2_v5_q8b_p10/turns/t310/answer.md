```python
import json, os
rows=[]
with open('gen_1.jsonl') as f:
    for line in f:
        rows.append(json.loads(line))
print(len(rows))
print(json.dumps(rows[0], indent=1)[:2000])
```