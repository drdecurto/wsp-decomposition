```python
# Simple direct analysis of gen_1.jsonl
import json
from collections import Counter

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
with open(f"{WORK}/gen_1.jsonl") as f:
    data = [json.loads(l) for l in f]

# Count correct vs incorrect
correct_count = sum(1 for d in data if d.get("correct"))
print(f"Correct: {correct_count}/{len(data)}")

# Failure type counts
fails = Counter()
for d in data:
    if d.get("failure"):
        fails[d["failure"]] += 1
print("Failure counts:", dict(fails))
```