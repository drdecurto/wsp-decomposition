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

# The model outputs decimal approximations instead of exact rationals.
# Check: what does gold look like when the answer is an integer?

int_gold = 0
frac_gold = 0
for r in rows:
    gold = P.get(r["id"])
    if gold is None:
        continue
    g = gold["gold_response"]
    ans = json.loads(g)["answer"]
    for k, v in ans.items():
        if isinstance(v, str):
            if "/" in v:
                frac_gold += 1
            else:
                int_gold += 1

print(f"integer gold answers: {int_gold}, fractional gold answers: {frac_gold}")
```