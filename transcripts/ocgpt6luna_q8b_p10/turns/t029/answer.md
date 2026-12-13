```python
# Hypothesis: the candidate edit has no measurable effect, so inspect token-level activations on matched rational versus decimal answers before deciding whether any targeted edit is justified.
import json, os

items = json.load(open(os.path.join(WORK, "matched_rational_items.json")))
print("matched teacher-forced items:", len(items), "examples:",
      [(x["id"], x["completion"][:110]) for x in items[:4]])
```