```python
# Deep analysis: of wrong_answer failures, how many have correct VALUE but wrong FORMAT?
import json, collections
from fractions import Fraction

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

# Load practice data
practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
practice = {}
with open(practice_path) as f:
    for line in f:
        r = json.loads(line)
        practice[r["id"]] = r

# Load generation results
gen_data = []
with open(WORK + "/gen_1.jsonl") as f:
    for line in f:
        gen_data.append(json.loads(line))

def parse_rational(s):
    """Parse a rational string like '30935/3' or '103' or '-5/2'"""
    if isinstance(s, (int, float)):
        return Fraction(str(s))
    s = str(s).strip()
    if '/' in s:
        parts = s.split('/')
        if len(parts) == 2:
            try:
                return Fraction(int(parts[0].strip()), int(parts[1].strip()))
            except:
                return None
    try:
        return Fraction(s)
    except:
        return None

def values_equal(model_val, gold_val):
    """Check if model value equals gold value as exact rationals"""
    m = parse_rational(model_val)
    g = parse_rational(gold_val)
    if m is None or g is None:
        return False
    return m == g

# Analyze wrong_answer failures
wrong_answer = [r for r in gen_data if not r["correct"] and r["failure"] == "wrong_answer"]

correct_value_wrong_format = 0
wrong_value = 0
format_mismatch_only = 0

details = []
for r in wrong_answer:
    try:
        resp = json.loads(r["response"])
        model_ans = resp.get("answer", {})
        
        # Get gold
        p = practice[r["id"]]
        gold = json.loads(p["gold_response"])
        gold_ans = gold.get("answer", {})
        
        # Check if keys match
        if set(model_ans.keys()) != set(gold_ans.keys()):
            wrong_value += 1
            continue
        
        # Check each value
        all_values_match = True
        any_format_issue = False
        for k in gold_ans:
            if k in model_ans:
                mv = model_ans[k]
                gv = gold_ans[k]
                if not values_equal(mv, gv):
                    all_values_match = False
                    break
            else:
                all_values_match = False
                break
        
        if all_values_match:
            correct_value_wrong_format += 1
        else:
            wrong_value += 1
            
    except Exception as e:
        wrong_value += 1

print(f"Of {len(wrong_answer)} wrong_answer failures:")
print(f"  Correct value, wrong format: {correct_value_wrong_format}")
print(f"  Wrong value: {wrong_value}")
print(f"  Potential gain from format fix: {correct_value_wrong_format/512*100:.1f}%")
```