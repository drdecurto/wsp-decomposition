```python
# Show diverse examples: different views and statuses
import json, collections

practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(practice_path) as f:
    for line in f:
        rows.append(json.loads(line))

# Check word level: only first line is the "kind" here, we need actual user messages
# Look at actual prompt format
r = rows[0]
print("PROMPT:")
print(r["prompt"])
print()
print("WORLD:")
print(json.dumps(r["world"], indent=1)[:1500])
```