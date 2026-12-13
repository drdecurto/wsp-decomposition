```python
# Deep analysis: how many wrong_answer failures are format issues vs actual errors?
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

# Key question: is the model getting the RIGHT value but expressing it as a decimal
# instead of the required exact rational/fraction string?
# e.g. model: '10311.666666666666', gold: '30935/3'  (same value, wrong format)
# vs. model computing a genuinely different number.

# Classify failures
format_decimal_vs_fraction = 0  # model has right value but as truncated decimal
actual_wrong_value = 0
parse_failures = 0

for r in gen_data:
    if r["correct"] or r["failure"] != "wrong_answer":
        continue
    try:
        resp = json.loads(r["response"])
        model_ans = resp.get("answer", {})
        gold_data = json.loads(practice[r["id"]]["gold_response"])
        gold_ans = gold_data.get("answer", {})
        
        # Check if keys match
        if set(model_ans.keys()) != set(gold_ans.keys()):
            actual_wrong_value += 1
            continue
        
        # Check each answer value
        for k in gold_ans:
            if k not in model_ans:
                actual_wrong_value += 1
                break
            mv = model_ans[k]
            gv = gold_ans[k]
            # Parse as Fraction
            try:
                mv_frac = Fraction(str(mv))
                gv_frac = Fraction(str(gv))
                if mv_frac == gv_frac:
                    # Values match exactly - but maybe format differs?
                    if str(mv) != str(gv):
                        # Different string representation but same value
                        format_decimal_vs_fraction += 1
                    break
                else:
                    actual_wrong_value += 1
                    break
            except (ValueError, ZeroDivisionError):
                actual_wrong_value += 1
                break
    except Exception:
        parse_failures += 1

print(f"wrong_answer failure analysis ({len([r for r in gen_data if not r['correct'] and r['failure'] == 'wrong_answer'])} cases):")
print(f"  Model has right value, but different format: {format_decimal_vs_fraction}")
print(f"  Actually wrong value: {actual_wrong_value}")
print(f"  Parse failures: {parse_failures}")
```