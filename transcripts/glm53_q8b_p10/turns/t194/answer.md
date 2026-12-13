```python
import json
from fractions import Fraction
from collections import Counter

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
P = "$WSP_ROOT/wsp/practice"

gen = []
with open(W + "/gen_1.jsonl") as f:
    for line in f:
        if line.strip():
            gen.append(json.loads(line))

practice = {}
with open(P + "/practice.jsonl") as f:
    for line in f:
        if line.strip():
            row = json.loads(line)
            practice[row["id"]] = row

def parse_rational(s):
    try:
        if isinstance(s, (int, float)):
            return Fraction(s).limit_denominator(10**12)
        s = str(s).strip()
        if "/" in s:
            num, den = s.split("/")
            return Fraction(int(num), int(den))
        if "." in s:
            return Fraction(s)
        return Fraction(int(s))
    except:
        return None

# Among wrong_answer failures, categorize:
# 1. Format-only: model's decimal is numerically ≈ gold's fraction (within 1e-9 relative)
# 2. Arithmetic error: values genuinely differ
wrong_answer = [d for d in gen if d["failure"] == "wrong_answer"]

n_format = 0
n_arith = 0
format_examples = []
arith_examples = []

for d in wrong_answer:
    p = practice[d["id"]]
    gold = json.loads(p["gold_response"])
    try:
        resp = json.loads(d["response"])
    except:
        continue
    gold_ans = gold.get("answer", {})
    model_ans = resp.get("answer", {})
    if not gold_ans or not model_ans:
        continue
    
    gv = list(gold_ans.values())[0]
    mv = list(model_ans.values())[0]
    
    gv_frac = parse_rational(gv)
    mv_frac = parse_rational(mv)
    
    if gv_frac is None or mv_frac is None:
        continue
    
    # Check if same value within tolerance
    if gv_frac == mv_frac:
        n_format += 1
        format_examples.append((d["id"], str(gv), str(mv)))
    else:
        # Check relative difference
        try:
            gv_float = float(gv_frac)
            mv_float = float(mv_frac)
            if gv_float != 0 and abs(mv_float - gv_float) / abs(gv_float) < 1e-6:
                n_format += 1
                format_examples.append((d["id"], str(gv), str(mv)))
                continue
        except:
            pass
        n_arith += 1
        arith_examples.append((d["id"], str(gv), str(mv)))

print(f"wrong_answer failures: {len(wrong_answer)}")
print(f"  Format-only (same value, decimal vs fraction): {n_format}")
print(f"  Arithmetic error (genuinely different values): {n_arith}")

print("\nFormat-only examples (gold | model):")
for pid, gv, mv in format_examples[:8]:
    print(f"  {gv} | {mv}")

print("\nArithmetic error examples (gold | model):")
for pid, gv, mv in arith_examples[:8]:
    print(f"  {gv} | {mv}")
```