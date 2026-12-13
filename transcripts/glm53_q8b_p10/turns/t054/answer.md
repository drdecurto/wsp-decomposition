```python
# Deep analysis: what exactly is wrong with the model's answers?
import json, collections, re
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

def parse_float(v):
    """Try to parse as float, return None on failure."""
    try:
        return float(str(v))
    except Exception:
        return None

def parse_frac(v):
    """Try to parse as exact Fraction."""
    if v is None: return None
    s = str(v).strip()
    try:
        return Fraction(s)
    except Exception:
        return None

# Analyze wrong_answer failures: is the model's value CLOSE to gold's?
# This distinguishes "wrong formula/calculation" from "formatting issue"
same_value, close_value, far_value = 0, 0, 0
close_examples = []
far_examples = []

for r in gen_data:
    if r["correct"] or r["failure"] != "wrong_answer":
        continue
    try:
        resp = json.loads(r["response"])
        model_ans = resp.get("answer", {})
        gold_data = json.loads(practice[r["id"]]["gold_response"])
        gold_ans = gold_data.get("answer", {})
        
        if set(model_ans.keys()) != set(gold_ans.keys()):
            far_value += 1
            far_examples.append(r)
            continue
        
        # Compare values as floats
        all_match = True
        rel_errors = []
        for k in gold_ans:
            mv = parse_float(model_ans.get(k))
            gv = parse_float(gold_ans.get(k))
            if mv is None or gv is None:
                all_match = False
                break
            if abs(mv - gv) > 1e-9 * max(1, abs(gv)):
                rel_errors.append(abs(mv - gv) / max(abs(gv), 1e-12))
        
        if all_match:
            same_value += 1
        elif rel_errors and max(rel_errors) < 0.01:  # within 1%
            close_value += 1
            close_examples.append(r)
        else:
            far_value += 1
            far_examples.append(r)
    except Exception as e:
        far_value += 1
        far_examples.append(r)

print("=== wrong_answer analysis ===")
print(f"Same value (numerically identical): {same_value}")
print(f"Close value (within 1% rel error): {close_value}")
print(f"Far/different value: {far_value}")
print(f"Total: {same_value + close_value + far_value}")
```