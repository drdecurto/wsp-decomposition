```python
# Check if the model's answer matches gold when considering decimal expansion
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

def try_to_fraction(v):
    """Try to convert any numeric-ish value to a Fraction."""
    try:
        return Fraction(str(v))
    except (ValueError, ZeroDivisionError):
        return None

# For wrong_answer failures, count how many have the SAME numeric value
# when the model's decimal (e.g. '10311.666666666666') is compared with gold's rational (e.g. '30935/3')
same_value = 0
diff_value = 0
for r in [r for r in gen_data if not r["correct"] and r["failure"] == "wrong_answer"]:
    resp = json.loads(r["response"])
    model_ans = resp.get("answer", {})
    gold = json.loads(practice[r["id"]]["gold_response"])
    gold_ans = gold.get("answer", {})
    same = True
    for k in gold_ans:
        if k not in model_ans:
            same = False; break
        mf = try_to_fraction(str(model_ans[k]))
        gf = try_to_fraction(str(gold_ans[k]))
        if mf is None or gf is None or mf != gf:
            same = False; break
    if same:
        same_value += 1
    else:
        diff_value += 1

print(f"Among wrong_answer failures:")
print(f"  same numeric value as gold (format issue only): {same_value}")
print(f"  genuinely different value: {diff_value}")

# Overall accuracy accounting
n = len(gen_data)
correct = sum(1 for r in gen_data if r["correct"])
print(f"\nOverall: n={n}, correct={correct}, accuracy={100*correct/n:.2f}%")
```