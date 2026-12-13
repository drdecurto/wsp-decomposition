```python
# gold_response may be string or dict - handle both
import json
from collections import Counter

PRACT = "$WSP_ROOT/wsp/practice/practice.jsonl"
with open(PRACT) as f:
    practice = [json.loads(l) for l in f]

def get_gold(p):
    g = p["gold_response"]
    if isinstance(g, str):
        g = json.loads(g)
    return g

statuses = Counter()
answer_keys = Counter()
for p in practice:
    g = get_gold(p)
    statuses[g.get("status", "?")] += 1
    if g.get("status") == "solved":
        ans = g.get("answer", {})
        if isinstance(ans, dict) and ans:
            answer_keys[tuple(sorted(ans.keys()))] += 1
        else:
            answer_keys["EMPTY"] += 1

print("Gold statuses:", dict(statuses))
print("\nAnswer keys (solved only):")
for keys, count in answer_keys.most_common(15):
    print(f"  {keys}: {count}")
```