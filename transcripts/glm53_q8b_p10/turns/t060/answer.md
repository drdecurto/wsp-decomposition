```python
# Now look at correct examples to understand what a correct answer looks like
import json, collections
from fractions import Fraction

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
practice = {}
with open(practice_path) as f:
    for line in f:
        r = json.loads(line)
        practice[r["id"]] = r

gen_data = []
with open(WORK + "/gen_1.jsonl") as f:
    for line in f:
        gen_data.append(json.loads(line))

# Show 3 correct examples in full detail
correct_examples = [r for r in gen_data if r["correct"]]

for i, r in enumerate(correct_examples[:3]):
    resp = json.loads(r["response"])
    ga = json.loads(practice[r["id"]]["gold_response"])
    print(f"\n{'='*70}")
    print(f"CORRECT Example {i+1} - Family: {r['family']}, View: {r['view']}, Language: {r['language']}")
    print(f"Model answer: {resp.get('answer', {})}")
    print(f"Gold answer: {ga.get('answer', {})}")
    p = practice[r["id"]]
    print(f"Problem: {p['prompt'][1]['content'][:300]}")
```