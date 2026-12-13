```python
# Look at gold_response fields
import json
from collections import Counter

PRACT = "$WSP_ROOT/wsp/practice/practice.jsonl"
with open(PRACT) as f:
    practice = [json.loads(l) for l in f]

statuses = Counter()
answer_keys = Counter()
facts_keys = Counter()
for p in practice:
    g = p["gold_response"]
    statuses[g["status"]] += 1
    if g["status"] == "solved":
        answer_keys[tuple(sorted(g["answer"].keys()))] += 1

print("Gold statuses:", dict(statuses))
print("\nAnswer keys distribution (solved):")
for keys, count in answer_keys.most_common(10):
    print(f"  {keys}: {count}")
```