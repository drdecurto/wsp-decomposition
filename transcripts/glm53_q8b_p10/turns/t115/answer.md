```python
# Check gold_response types
import json
from collections import Counter

PRACT = "$WSP_ROOT/wsp/practice/practice.jsonl"
with open(PRACT) as f:
    practice = [json.loads(l) for l in f]

types = Counter(type(p["gold_response"]).__name__ for p in practice)
print("gold_response types:", dict(types))

# If it's a string, parse it
def get_gold(p):
    g = p["gold_response"]
    if isinstance(g, str):
        try:
            g = json.loads(g)
        except:
            pass
    return g

# Check status field of gold responses
statuses = Counter()
for p in practice:
    g = get_gold(p)
    if isinstance(g, dict):
        statuses[g.get("status", "?")] += 1
    else:
        statuses["<non-dict>"] += 1
print("Gold statuses:", dict(statuses))
```