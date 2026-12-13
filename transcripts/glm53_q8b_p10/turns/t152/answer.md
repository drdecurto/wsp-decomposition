```python
import json, collections

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
rows = [json.loads(l) for l in open(W + "/gen_1.jsonl")]

# Verify hypothesis: wrong_answer failures are mostly "decimal instead of exact rational"
# Gold answers are exact rational strings like "30935/3"; model outputs "10311.666666666666"
from fractions import Fraction

def parse_rational(s):
    try:
        return Fraction(str(s))
    except Exception:
        return None

wa = [r for r in rows if r.get("failure") == "wrong_answer"]
print(f"wrong_answer rows: {len(wa)}")

decimal_vs_frac = 0
exact_match_but_format = 0
truly_wrong = 0
examples = []

for r in wa:
    # find the gold row
    gold = None
    # we stored full row; gold response is in the row? No - let me check keys
    pass

print("row keys:", sorted(rows[0].keys()))
```