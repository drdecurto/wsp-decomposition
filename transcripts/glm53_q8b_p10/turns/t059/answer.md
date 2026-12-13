```python
# Look at all failure types in detail with examples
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

# Show 5 examples of truly-wrong values with full detail to understand the failure mode
wrong_answer = [r for r in gen_data if not r["correct"] and r["failure"] == "wrong_answer"]
print(f"Total wrong_answer: {len(wrong_answer)}")

shown = 0
for r in wrong_answer:
    if shown >= 5:
        break
    try:
        resp = json.loads(r["response"])
        ma = resp.get("answer", {})
        ga = json.loads(practice[r["id"]]["gold_response"]).get("answer", {})
        
        print(f"\n{'='*70}")
        print(f"Family: {r['family']}, View: {r['view']}, Language: {r['language']}")
        print(f"Model answer: {ma}")
        print(f"Gold answer: {ga}")
        
        # Also show the problem itself
        p = practice[r["id"]]
        print(f"\nProblem (user prompt):")
        print(p["prompt"][1]["content"][:500])
    except Exception as e:
        print(f"Error: {e}")
    shown += 1
```