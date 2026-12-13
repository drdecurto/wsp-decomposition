```python
import json
rows=[json.loads(l) for l in open('gen_1.jsonl')]
print(rows[0].keys())
fails=[r for r in rows if not r.get('correct', False)]
print(len(fails))
# inspect structure of a row
r=rows[0]
for k,v in r.items():
    s=str(v)
    print(k, ':', s[:300])
```