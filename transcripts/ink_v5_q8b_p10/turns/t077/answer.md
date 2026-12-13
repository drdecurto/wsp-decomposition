```python
import json
from collections import Counter
with open("gen_3_edited.jsonl") as f:
    edits = [json.loads(line) for line in f]
with open("gen_3_original.jsonl") as f:
    origs = [json.loads(line) for line in f]
print("edited count", len(edits), "orig count", len(origs))
for label, arr in [("edited", edits), ("orig", origs)]:
    c = Counter()
    for r in arr:
        c[r.get("failure","none")] += 1
    print(label, dict(c))
```