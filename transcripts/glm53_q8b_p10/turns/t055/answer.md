```python
# Continue deep analysis: of the 301 "far" values, how close are they?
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
    try:
        return float(str(v))
    except Exception:
        return None

# Of wrong_answer failures, classify by how close model's value is to gold's
exact, approx, far = 0, 0, 0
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
            far += 1; far_examples.append(("keys", r)); continue
        
        any_exact, any_close = False, False
        for k in gold_ans:
            mv = parse_float(model_ans.get(k))
            gv = parse_float(gold_ans.get(k))
            if mv is None or gv is None:
                continue
            if abs(mv - gv) < 1e-12:
                any_exact = True
            elif abs(mv - gv) / max(abs(gv), 1e-12) < 0.05:
                any_close = True
        
        if any_exact:
            exact += 1
        elif any_close:
            approx += 1
        else:
            far += 1
            if len(far_examples) < 5:
                far_examples.append(("value", r))
    except Exception as e:
        far += 1

print("=== wrong_answer: value closeness ===")
print(f"Exactly matching: {exact}")
print(f"Approximately matching (within 5%): {approx}")
print(f"Different: {far}")
print(f"Total: {exact + approx + far}")
print()

# Show a couple of "far" examples to understand the failure
for tag, r in far_examples[:2]:
    print(f"--- {tag} example ---")
    resp = json.loads(r["response"])
    model_ans = resp.get("answer", {})
    gold_data = json.loads(practice[r["id"]]["gold_response"])
    gold_ans = gold_data.get("answer", {})
    print(f"Model answer: {model_ans}")
    print(f"Gold answer: {gold_ans}")
    print(f"Model response: {r['response'][:500]}")
    print()
```