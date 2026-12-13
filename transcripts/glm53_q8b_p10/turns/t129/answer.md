```python

import json
from fractions import Fraction

work = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"

practice = {}
with open(practice_path) as f:
    for line in f:
        row = json.loads(line)
        practice[row["id"]] = row

gen_results = []
with open(work + "/gen_1.jsonl") as f:
    for line in f:
        gen_results.append(json.loads(line))

def parse_rational(s):
    """Parse a string as an exact rational."""
    if not isinstance(s, str):
        return None
    s = s.strip()
    if '/' in s:
        parts = s.split('/')
        if len(parts) == 2:
            try:
                return Fraction(int(parts[0].strip()), int(parts[1].strip()))
            except:
                return None
    try:
        return Fraction(s)
    except:
        return None

# Check: is the model's decimal numerically equal to the gold's fraction?
# I.e., is the model getting the right answer but in the wrong format?

wrong_answer = [r for r in gen_results if r.get("failure") == "wrong_answer"]

results = {"exact_match": 0, "close_match": 0, "far_off": 0, "cant_parse": 0, "missing_key": 0}

for r in wrong_answer:
    prob = practice.get(r["id"])
    if not prob:
        continue

    try:
        model_resp = json.loads(r["response"])
        model_answer = model_resp.get("answer", {})
        gold_resp = json.loads(prob.get("gold_response", "{}"))
        gold_answer = gold_resp.get("answer", {})
    except:
        results["cant_parse"] += 1
        continue

    for key, gold_val in gold_answer.items():
        model_val = model_answer.get(key, None)
        if model_val is None:
            results["missing_key"] += 1
            continue
        gv = parse_rational(str(gold_val))
        mv = parse_rational(str(model_val))
        if gv is None or mv is None:
            results["cant_parse"] += 1
            continue
        if gv == mv:
            results["exact_match"] += 1
        else:
            # Check how close they are
            gf = float(gv)
            mf = float(mv)
            if abs(gf - mf) < 0.01 * max(abs(gf), 1.0):
                results["close_match"] += 1
            else:
                results["far_off"] += 1

print("Comparison of model answers vs gold answers for wrong_answer failures:")
for k, v in results.items():
    print(f"  {k}: {v}")

# Now look at some examples where the model got a value far off
# to understand what's going wrong
print("\n\nLet me look at some examples where model is far off:")
for r in wrong_answer[:10]:
    prob = practice.get(r["id"])
    if not prob:
        continue
    try:
        model_resp = json.loads(r["response"])
        model_answer = model_resp.get("answer", {})
        gold_resp = json.loads(prob.get("gold_response", "{}"))
        gold_answer = gold_resp.get("answer", {})
    except:
        continue
    
    for key, gold_val in gold_answer.items():
        model_val = model_answer.get(key, None)
        if model_val is None:
            continue
        gv = parse_rational(str(gold_val))
        mv = parse_rational(str(model_val))
        if gv is None or mv is None:
            continue
        gf = float(gv)
        mf = float(mv)
        if abs(gf - mf) >= 0.01 * max(abs(gf), 1.0):
            print(f"\n  ID: {r['id'][:8]}, Family: {r['family']}, Lang: {r['language']}, View: {r['view']}")
            print(f"  Key: {key}, Gold: {gold_val}, Model: {model_val}")
            print(f"  Gold fraction: {gv}, Model fraction: {mv}")
            print(f"  Relative diff: {abs(gf - mf) / max(abs(gf), 1.0):.4f}")

```