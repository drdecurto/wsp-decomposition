```python
# Look at first 2 rows in detail, and count failure modes
import json
from collections import Counter

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

with open(f"{WORK}/gen_1.jsonl") as f:
    data = [json.loads(l) for l in f]

print("N:", len(data))
c = Counter(d["correct"] for d in data)
print("Correct:", c)

# Failure mode counts
fails = Counter()
for d in data:
    if d["failure"]:
        fails[d["failure"]] += 1
print("Failure counts:", dict(fails))

# Let's look at first 2 rows to see what the data looks like
for i in [0, 1]:
    d = data[i]
    print(f"\n--- Row {i} ---")
    print(f"id={d['id']}, family={d['family']}, view={d['view']}, language={d['language']}")
    print(f"completion_tokens={d['completion_tokens']}, correct={d['correct']}")
    print(f"finish_reason={d['finish_reason']}")
    print(f"failure={d['failure']}")
    print(f"response (first 500 chars): {d['response'][:500]}")
```