```python
import json
from fractions import Fraction
from collections import Counter

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
P = "$WSP_ROOT/wsp/practice"

gen = []
with open(W + "/gen_1.jsonl") as f:
    for line in f:
        if line.strip():
            gen.append(json.loads(line))

practice = {}
with open(P + "/practice.jsonl") as f:
    for line in f:
        if line.strip():
            row = json.loads(line)
            practice[row["id"]] = row

# Now the key question: WHAT is the grader doing?
# The task description says:
#   "numbers compared as exact rationals"
#   "answer must hold the exact answer as rational strings"
#
# So the grader likely parses both gold and model values as Fractions
# and compares.
#
# If gold = "30935/3" and model = "10311.666666666666",
# then Fraction("10311.666666666666") != Fraction("30935/3")
# because 10311.666666666666 ≠ 10311.666... (repeating)
#
# UNLESS the grader uses a tolerance or rounds...
#
# Let me check if the model ever outputs a fraction like "30935/3"
fraction_responses = 0
fraction_examples = []
for d in gen:
    try:
        resp = json.loads(d["response"])
        ans = resp.get("answer", {})
        for k, v in ans.items():
            if isinstance(v, str) and "/" in v:
                fraction_responses += 1
                fraction_examples.append(v)
                break
    except:
        pass

print(f"Responses with fraction answers: {fraction_responses}")
print("Examples:", fraction_examples[:10])

# And check: do any correct responses use decimal format?
# This would tell us the grader tolerates decimal approximations
correct_with_decimal = []
for d in gen:
    if not d["correct"]:
        continue
    try:
        resp = json.loads(d["response"])
        ans = resp.get("answer", {})
        for k, v in ans.items():
            if isinstance(v, str) and "." in v:
                correct_with_decimal.append((d["id"], v))
                break
    except:
        pass

print(f"\nCorrect responses with decimal answers: {len(correct_with_decimal)}")
for pid, v in correct_with_decimal[:10]:
    print(f"  {pid}: {v}")
```