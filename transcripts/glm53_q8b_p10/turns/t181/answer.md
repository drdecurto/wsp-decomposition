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

# Proper analysis: convert answers to Fractions and compare actual values
def to_fraction(val):
    """Convert a value (int, float, or string) to a Fraction"""
    if isinstance(val, (int, float)):
        return Fraction(val).limit_denominator(1000000)
    s = str(val).strip()
    if "/" in s:
        parts = s.split("/")
        if len(parts) == 2:
            try:
                return Fraction(int(parts[0].strip()), int(parts[1].strip()))
            except:
                return None
    try:
        return Fraction(s).limit_denominator(1000000)
    except:
        return None

n_format = 0
n_value = 0
examples_format = []
examples_value = []

for d in gen:
    if d["failure"] != "wrong_answer":
        continue
    p = practice[d["id"]]
    gold = json.loads(p["gold_response"])
    try:
        resp = json.loads(d["response"])
    except:
        continue
    
    gold_ans = gold.get("answer", {})
    model_ans = resp.get("answer", {})
    
    gold_vals = list(gold_ans.values()) if gold_ans else []
    model_vals = list(model_ans.values()) if model_ans else []
    
    if not gold_vals or not model_vals:
        continue
    
    # Convert both to Fractions
    gf = to_fraction(gold_vals[0])
    mf = to_fraction(model_vals[0])
    
    if gf is None or mf is None:
        continue
    
    if gf == mf:
        # Same value - must be a format issue
        n_format += 1
        examples_format.append((d["id"], gold_vals[0], model_vals[0]))
    else:
        # Different value - actual arithmetic error
        n_value += 1
        examples_value.append((d["id"], gold_vals[0], model_vals[0]))

print(f"Among wrong_answer failures:")
print(f"  Format issue (same value): {n_format}")
print(f"  Value error (different value): {n_value}")

# Show examples of format issues
print("\n=== FORMAT ISSUE EXAMPLES ===")
for i in range(min(5, len(examples_format))):
    pid, gv, mv = examples_format[i]
    print(f"  gold: {repr(gv)} | model: {repr(mv)}")

# Show examples of value errors
print("\n=== VALUE ERROR EXAMPLES ===")
for i in range(min(5, len(examples_value))):
    pid, gv, mv = examples_value[i]
    print(f"  gold: {repr(gv)} | model: {repr(mv)}")
```