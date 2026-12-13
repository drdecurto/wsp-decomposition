```python
# Hypothesis: Reload data and do a complete, rigorous breakdown of all 439 failures in gen_1.jsonl!
import json, os, math
import numpy as np
import torch
from collections import Counter, defaultdict
from fractions import Fraction

with open("gen_1.jsonl") as f:
    gen1 = [json.loads(line) for line in f]

practice_by_id = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        row = json.loads(line)
        practice_by_id[row["id"]] = row

# Let's check what order the grader checks things, and for each of the 512 items in gen1,
# check independently whether:
# 1. JSON is valid and has exact schema {status, answer, facts, explanation}
# 2. status matches gold["status"]
# 3. facts matches gold["facts"] (under exact rational comparison)
# 4. answer matches gold["answer"] (under exact rational comparison)

def val_equal(gv, pv):
    if gv is None:
        return pv is None
    if pv is None:
        return False
    # Try rational comparison first if gv parses as Fraction
    try:
        gf = Fraction(str(gv).strip())
        pf = Fraction(str(pv).strip())
        return gf == pf
    except:
        return str(gv).strip() == str(pv).strip()

def dict_equal(gd, pd):
    if not isinstance(pd, dict) or set(gd.keys()) != set(pd.keys()):
        return False
    return all(val_equal(gd[k], pd[k]) for k in gd)

# Verify our dict_equal against gen1 results
mismatch_grader = 0
indep_stats = defaultdict(lambda: Counter())
for r in gen1:
    p = practice_by_id[r["id"]]
    gold = json.loads(p["gold_response"])
    try:
        pred = json.loads(r["response"])
        valid_json = isinstance(pred, dict)
    except:
        valid_json = False
        pred = {}
    if not valid_json:
        indep_stats[r["family"]]["invalid_json"] += 1
        continue
    st_ok = (pred.get("status") == gold["status"])
    fa_ok = dict_equal(gold["facts"], pred.get("facts"))
    an_ok = dict_equal(gold["answer"], pred.get("answer"))
    
    indep_stats[r["family"]]["total_valid"] += 1
    if st_ok: indep_stats[r["family"]]["status_ok"] += 1
    if fa_ok: indep_stats[r["family"]]["facts_ok"] += 1
    if an_ok: indep_stats[r["family"]]["answer_ok"] += 1
    if st_ok and fa_ok and an_ok: indep_stats[r["family"]]["all_ok"] += 1
    if (st_ok and fa_ok and an_ok) != r["correct"]:
        mismatch_grader += 1
        print("Grader mismatch:", r["id"], r["correct"], r["failure"], st_ok, fa_ok, an_ok, gold, pred)

print("Grader mismatches with our exact function:", mismatch_grader)
for fam, st in sorted(indep_stats.items()):
    print(f"{fam:10s}: {dict(st)}")
```