```python
# Analyze integer_programming failures from gen_1
import json
from collections import Counter

PRACT = "$WSP_ROOT/wsp/practice/practice.jsonl"
WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

with open(PRACT) as f:
    pmap = {json.loads(l)["id"]: json.loads(l) for l in f}
with open(f"{WORK}/gen_1.jsonl") as f:
    data = [json.loads(l) for l in f]

print(f"Total: {len(data)}")
grades = Counter(d["grade"] for d in data)
print("Grades:", dict(grades))

# Failure type counts
fails = Counter()
for d in data:
    for f_ in d["failures"]:
        if f_ != "ok":
            fails[f_] += 1
print("Failure counts:", dict(fails))

# Show the family/lang/view distributions
fams = Counter(pmap[d["id"]]["family"] for d in data)
print("Families in gen_1:", dict(fams))
```