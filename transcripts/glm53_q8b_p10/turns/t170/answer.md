```python
import json
from collections import Counter

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

data = []
with open(W + "/gen_1.jsonl") as f:
    for line in f:
        line = line.strip()
        if line:
            data.append(json.loads(line))

# Distribution of failure among incorrect
fail = Counter()
for d in data:
    if not d["correct"]:
        fail[d["failure"] if d["failure"] is not None else "unknown"] += 1
print("Failure types among incorrect:", dict(fail))

# Let's look at the fields present in the rows: keys union
allkeys = Counter()
for d in data:
    allkeys.update(d.keys())
print("All keys:", dict(allkeys))
```