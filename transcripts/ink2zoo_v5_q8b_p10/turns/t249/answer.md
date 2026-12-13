```python
# Inspect the generation results from pass 1 and the edited folder
import json, os
path = "gen_1.jsonl"
with open(path) as f:
    rows = [json.loads(l) for l in f]
print(len(rows), rows[0].keys())
print(json.dumps(rows[0], indent=1)[:3000])
print("edited folder:", os.listdir("edited"))
```