```python
# Look at wrong_answer examples - what does the model produce vs gold?
import json
from collections import Counter

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

with open(f"{WORK}/gen_1.jsonl") as f:
    data = [json.loads(l) for l in f]

# Get the practice data for cross-referencing gold answers
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    practice = [json.loads(l) for l in f]
pmap = {p["id"]: p for p in practice}

# Let's look at wrong_answer failures - what's the pattern?
wrong_answer = [d for d in data if d["failure"] == "wrong_answer"]
print(f"wrong_answer failures: {len(wrong_answer)}")

# Show first 3 in detail
for i, d in enumerate(wrong_answer[:3]):
    print(f"\n{'='*70}")
    print(f"Example {i+1}: id={d['id']}, family={d['family']}, lang={d['language']}, view={d['view']}")
    print(f"Expected status: {d['expected_status']}")
    print(f"Response (first 600 chars):")
    print(d['response'][:600])
```