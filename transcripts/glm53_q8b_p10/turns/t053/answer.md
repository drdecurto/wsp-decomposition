```python
# Fix parsing: use sympy-free Fraction parsing robustly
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

def to_frac(v):
    """Robust: handle int, float, str, None; return Fraction or None."""
    if v is None:
        return None
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        try:
            return Fraction(str(v))
        except Exception:
            return None
    s = str(v).strip()
    # try Fraction parsing on things like '30935/3', '103', '-5/2'
    try:
        return Fraction(s)
    except Exception:
        pass
    # try decimal like '10311.666666666666'
    try:
        return Fraction(float(s))
    except Exception:
        return None

same, diff = 0, 0
examples = []
for r in gen_data:
    if r["correct"] or r["failure"] != "wrong_answer":
        continue
    resp = json.loads(r["response"])
    ma = resp.get("answer", {})
    g = json.loads(practice[r["id"]]["gold_response"])
    ga = g.get("answer", {})
    ok = True
    for k in ga:
        if k not in ma:
            ok = False; break
        mf = to_frac(ma[k]); gf = to_frac(ga[k])
        if mf is None or gf is None or mf != gf:
            ok = False; break
    if ok:
        same += 1
        if len(examples) < 3:
            examples.append((r["id"], str(ma)[:200]))
    else:
        diff += 1

print(f"wrong_answer: numerically identical to gold = {same}, different = {diff}")
for e in examples:
    print(e)
```