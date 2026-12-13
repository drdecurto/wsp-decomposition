```python
# Load generation results and summarize failures in detail
import json, collections
rows = [json.loads(l) for l in open('gen_1.jsonl')]
print(len(rows), rows[0].keys())
print(json.dumps(rows[0], indent=1)[:2000])
```