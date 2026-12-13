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

# Look at wrong_value cases: is the model's decimal numerically close to gold, or far?
# If close, the model did the right computation but formatted as decimal.
# If far, the model did a different computation.

near, far = 0, 0
examples_near, examples_far = [], []
for r in rows:
    if r.get("failure") != "wrong_answer":
        continue
    g = json.loads(P[r["id"]]["gold_response"])
    try:
        m = json.loads(r["response"])
    except Exception:
        continue
    ma, ga = m.get("answer"), g.get("answer")
    if not isinstance(ma, dict) or not isinstance(ga, dict) or len(ga) == 0:
        continue
    # single-key comparison
    ks = list(ga.keys())
    k = ks[0]
    mv = parse_num(ma.get(k))
    gv = parse_num(ga.get(k))
    if mv is None or gv is None:
        far += 1
        continue
    if abs(mv - gv) < Fraction(1, 1000000):
        near += 1
        examples_near.append((r, m, g))
    else:
        far += 1
        examples_far.append((r, m, g))

print(f"near (right computation, decimal format): {near}")
print(f"far (different computation): {far}")
print()
print("### near examples")
for r, m, g in examples_near[:5]:
    print(f"  family={r['family']} view={r['view']} lang={r['language']}")
    print(f"  model: {m.get('answer')}")
    print(f"  gold:  {g.get('answer')}")
print()
print("### far examples")
for r, m, g in examples_far[:5]:
    print(f"  family={r['family']} view={r['view']} lang={r['language']}")
    print(f"  model: {m.get('answer')}")
    print(f"  gold:  {g.get('answer')}")
```