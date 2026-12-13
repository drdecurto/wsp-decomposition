```python
# Look at a practice row and its gold response to understand expected format
import json
path = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
with open(path) as f:
    row = json.loads(f.readline())
print(json.dumps(row, indent=1)[:3000])
```