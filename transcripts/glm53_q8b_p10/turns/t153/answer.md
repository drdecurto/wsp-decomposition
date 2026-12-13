```python
import json, collections
from fractions import Fraction

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
rows = [json.loads(l) for l in open(W + "/gen_1.jsonl")]

# Load practice data to get gold responses
P = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        d = json.loads(line)
        P[d["id"]] = d
print("practice rows:", len(P))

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
    # The model response is a string; parse it to find the answer value
    resp_text = r["response"]
    # try to extract "answer": {...} from the response
    # the response may be json or a fragment; just count fractions
    # We check: does the gold answer contain a fraction like "30935/3"?
    pass
```