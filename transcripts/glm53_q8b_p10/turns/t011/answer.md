```python
# Read the practice data and summarize its structure
import json
from collections import Counter

PATH = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(PATH) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        rows.append(json.loads(line))

print("total rows:", len(rows))
print("families:", Counter(r["family"] for r in rows))
print("views:", Counter(r["view"] for r in rows))
print("languages:", sorted(set(r["language"] for r in rows)))
```