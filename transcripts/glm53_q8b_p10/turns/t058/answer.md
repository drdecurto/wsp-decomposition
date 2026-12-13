```python
# Detailed analysis of failures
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

# Count: model gets value right when rounded to gold's decimals?
def parse_float(v):
    try:
        return float(str(v))
    except Exception:
        return None

# Track: how many failures are because model outputs decimal approximation
# instead of exact fraction (e.g., "10311.666666666666" vs "30935/3")
exact_but_decimal = 0
true_wrong = 0
examples_shown = 0

for r in gen_data:
    if r["correct"] or r["failure"] != "wrong_answer":
        continue
    try:
        resp = json.loads(r["response"])
        ma = resp.get("answer", {})
        gold_data = json.loads(practice[r["id"]]["gold_response"])
        ga = gold_data.get("answer", {})
        
        # Track keys
        model_keys = set(ma.keys())
        gold_keys = set(ga.keys())
        if model_keys != gold_keys:
            true_wrong += 1
            if examples_shown < 3:
                print(f"KEYS MISMATCH: model={model_keys}, gold={gold_keys}")
                examples_shown += 1
            continue
        
        # Check for exact-value-different-format case
        # model gives decimal, gold gives fraction
        value_same = False
        for k in ga:
            mv = parse_float(ma.get(k))
            gv = parse_float(ga.get(k))
            if mv is not None and gv is not None and abs(mv - gv) < 1e-9 * max(1, abs(gv)):
                value_same = True
        
        if value_same:
            exact_but_decimal += 1
        else:
            true_wrong += 1
    except Exception as e:
        true_wrong += 1

print(f"\nAmong 326 wrong_answer failures:")
print(f"  Exact value but decimal format: {exact_but_decimal}")
print(f"  Truly different value: {true_wrong}")
```