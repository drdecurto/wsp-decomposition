```python
# Hypothesis: many failures are decimals where the value equals the gold rational; count exact-value-but-wrong-format failures.
import json, re
from fractions import Fraction

def parse_json(text):
    try: return json.loads(text)
    except Exception: return None

def numval(v):
    try:
        return Fraction(v)
    except Exception:
        try:
            return Fraction(str(float(v)))
        except Exception:
            return None

gen1 = [json.loads(l) for l in open("gen_1.jsonl")]
keep = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        row = json.loads(line)
        if row["id"] in {r["id"] for r in gen1}:
            keep[row["id"]] = row

from collections import Counter
cat = Counter()
byfam_cat = {}
for g in gen1:
    pr = keep.get(g["id"])
    if not pr: continue
    fam = g["family"]
    d = byfam_cat.setdefault(fam, Counter())
    resp = parse_json(g["response"])
    gold = parse_json(pr["gold_response"])
    if resp is None or gold is None:
        cat["unparseable"] += 1; d["unparseable"] += 1; continue
    if g["correct"]:
        cat["correct"] += 1; d["correct"] += 1; continue
    if resp.get("status") != gold.get("status"):
        cat["status"] += 1; d["status"] += 1; continue
    ra, ga = resp.get("answer"), gold.get("answer")
    rf, ff = resp.get("facts"), gold.get("facts")
    if ra == ga and rf != ff:
        cat["facts_only"] += 1; d["facts_only"] += 1; continue
    if not isinstance(ra, dict) or not isinstance(ga, dict) or set(ra)!=set(ga):
        cat["answer_struct"] += 1; d["answer_struct"] += 1; continue
    # compare each numeric value
    exact = True; approx = True
    for k in ga:
        gv = numval(ga[k]); rv = numval(ra[k])
        if gv is None or rv is None:
            exact = False; approx = False; break
        if rv != gv:
            exact = False
            # float closeness
            try:
                if abs(float(rv) - float(gv)) > max(1e-6, 1e-9*abs(float(gv))):
                    approx = False
            except Exception:
                approx = False
    if exact:
        cat["facts_not_answer"] += 1; d["facts_not_answer"] += 1
    elif approx:
        cat["value_ok_format_bad"] += 1; d["value_ok_format_bad"] += 1
    else:
        cat["value_wrong"] += 1; d["value_wrong"] += 1

print("overall:", dict(cat), "total", sum(cat.values()))
for fam, d in sorted(byfam_cat.items()):
    print(fam, dict(d))
```