```python
import json, collections
from fractions import Fraction

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
rows = [json.loads(l) for l in open(W + "/gen_1.jsonl")]

P = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        d = json.loads(line)
        P[d["id"]] = d

def parse_rational(s):
    try:
        return Fraction(str(s))
    except Exception:
        return None

wa = [r for r in rows if r.get("failure") == "wrong_answer"]
print(f"wrong_answer rows: {len(wa)}")

decimal_ish = 0
examples = []
for r in wa:
    gold = P.get(r["id"])
    if not gold:
        continue
    # Parse model response JSON to get answer value
    try:
        model_obj = json.loads(r["response"])
        ans = model_obj.get("answer")
    except Exception:
        try:
            # response might be a raw number string
            ans = r["response"]
        except Exception:
            ans = None
    
    # gold answer
    try:
        gold_obj = json.loads(gold["gold_response"])
        gold_ans = gold_obj.get("answer")
    except Exception:
        gold_ans = None
    
    if isinstance(ans, (int, float)) and isinstance(gold_ans, (int, float)):
        if abs(ans - gold_ans) > 1e-9:
            decimal_ish += 1
    elif isinstance(ans, str) and isinstance(gold_ans, str):
        a = parse_rational(ans)
        g = parse_rational(gold_ans)
        if a is not None and g is not None and a != g:
            decimal_ish += 1

print(f"cases where model gave wrong numeric value: {decimal_ish}")
print(f"cases where model failed to parse: {len(wa) - decimal_ish}")

# Show a few wrong_answer examples with gold comparison
shown = 0
for r in wa:
    gold = P.get(r["id"])
    if not gold or shown >= 5:
        continue
    print(f"\n--- family={r['family']} view={r['view']} lang={r['language']}")
    print(f"model answer: {json.loads(r['response']).get('answer')}")
    gold_obj = json.loads(gold["gold_response"])
    print(f"gold answer: {gold_obj.get('answer')}")
    shown += 1
```