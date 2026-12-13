```python
# Check gen_1 and sweep results
import json
with open('gen_1.jsonl') as fh:
    d = json.loads(fh.readline())
print(list(d.keys()))
# summarize if it's a comparison record
```