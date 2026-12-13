```python
# gold_response is a JSON string - parse it and look at structure
import json
from collections import Counter

PRACT = "$WSP_ROOT/wsp/practice/practice.jsonl"
with open(PRACT) as f:
    practice = [json.loads(l) for l in f]

parsed = []
for p in practice:
    g = p["gold_response"]
    try:
        g = json.loads(g)
    except Exception as e:
        g = {"parse_error": str(e)}
    parsed.append(g)

# Look at statuses
statuses = Counter(g.get("status", "?") for g in parsed)
print("Statuses:", dict(statuses))

# Look at answer formats
ans_formats = Counter()
for g in parsed:
    if g.get("status") == "solved":
        for v in g.get("answer", {}).values():
            if isinstance(v, str):
                if "/" in v:
                    ans_formats["fraction"] += 1
                elif "." in v:
                    ans_formats["decimal"] += 1
                else:
                    ans_formats["integer_str"] += 1
            else:
                ans_formats[type(v).__name__] += 1
print("Answer formats:", dict(ans_formats))

# Check a needs_clarification example
for p, g in zip(practice, parsed):
    if g.get("status") == "needs_clarification":
        print("\nneeds_clarification example:")
        print(json.dumps(g, indent=1)[:600])
        break
```