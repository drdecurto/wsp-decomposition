```python
# Look at gold answer formats to understand what the model should output
import json, collections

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

# Gold format stats across this sample
frac, inte, other = 0, 0, 0
for r in gen_data:
    p = practice.get(r["id"])
    if not p:
        continue
    g = json.loads(p["gold_response"])
    ans = g.get("answer", {})
    for k, v in ans.items():
        s = str(v)
        if "/" in s:
            frac += 1
        else:
            inte += 1
print(f"gold answers: fraction-like={frac}, integer-like={inte}")

# What's the model's numeric accuracy? I.e., among failures classified wrong_answer,
# is the model's number actually numerically EQUAL to gold's rational when parsed as float?
# Use exact Fraction comparison on strings like '30935/3'.
from fractions import Fraction

def to_frac(v):
    if isinstance(v, (int, float)):
        return Fraction(str(v))
    s = str(v).strip()
    if "/" in s:
        a, b = s.split("/")
        try:
            return Fraction(int(a), int(b))
        except Exception:
            return None
    try:
        return Fraction(s)
    except Exception:
        return None

same, diff = 0, 0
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
    if ok: same += 1
    else: diff += 1
print(f"wrong_answer: numerically identical={same}, different={diff}")
```