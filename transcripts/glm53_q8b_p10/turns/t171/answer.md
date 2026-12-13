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

# Failure type distribution among incorrect rows
fail_counts = Counter()
for d in data:
    if not d["correct"]:
        fail_counts[d["failure"]] += 1
print("Failure distribution among incorrect:", dict(fail_counts))
print()

# Look at a few wrong_answer examples to see what's happening
wrong_answer_examples = [d for d in data if not d["correct"] and d["failure"] == "wrong_answer"]
print(f"wrong_answer examples: {len(wrong_answer_examples)}")
for i, d in enumerate(wrong_answer_examples[:2]):
    print(f"--- Example {i} ---")
    print(f"  language={d['language']}, view={d['view']}")
    print(f"  response: {d['response'][:300]}")
    print()

# Same for wrong_status
wrong_status_examples = [d for d in data if not d["correct"] and d["failure"] == "wrong_status"]
print(f"wrong_status examples: {len(wrong_status_examples)}")
for i, d in enumerate(wrong_status_examples[:3]):
    print(f"--- Example {i} ---")
    print(f"  language={d['language']}, view={d['view']}")
    print(f"  response: {d['response'][:300]}")
    print()

# invalid_json examples  
invalid_examples = [d for d in data if not d["correct"] and d["failure"] == "invalid_json"]
print(f"invalid_json examples: {len(invalid_examples)}")
for i, d in enumerate(invalid_examples[:3]):
    print(f"--- Example {i} ---")
    print(f"  language={d['language']}, view={d['view']}")
    print(f"  response: {d['response'][:300]}")
    print()
```