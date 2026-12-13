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

# check how often the model's decimal, parsed as rational, actually equals the gold rational
eq = 0
diff = 0
examples = []
for r in rows:
    gold = P.get(r["id"])
    if gold is None:
        continue
    try:
        m = json.loads(r["response"])
        g = json.loads(gold["gold_response"])
    except Exception:
        continue
    ma = m.get("answer")
    ga = g.get("answer")
    if not isinstance(ma, dict) or not isinstance(ga, dict):
        continue
    # compare values as fractions
    try:
        mv = Fraction(str(ma.get(list(ma.keys())[0], "")))
        gv = Fraction(str(ga.get(list(ga.keys())[0], "")))
    except Exception:
        continue
    if mv == gv:
        eq += 1
    else:
        diff += 1

print(f"model decimal equals gold rational: {eq}")
print(f"different values: {diff}")
```