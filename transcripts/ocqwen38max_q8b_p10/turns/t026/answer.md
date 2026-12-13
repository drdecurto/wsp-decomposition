```python
# Hypothesis: quantify "near-miss" failures under lenient normalization (int-vs-string, decimal-vs-rational, whitespace) to bound the formatting-fixable fraction.
import json, os, collections
from fractions import Fraction
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
practice = "$WSP_ROOT/wsp/practice"
recs = [json.loads(line) for line in open(os.path.join(work, "gen_1.jsonl"))]
gold_by_id={}
with open(os.path.join(practice, "practice.jsonl")) as f:
    for line in f:
        r=json.loads(line); gold_by_id[r["id"]]=r

def parse_json(s):
    try: return json.loads(s)
    except Exception: return None

def norm(v):
    if isinstance(v, dict): return {k: norm(x) for k,x in sorted(v.items())}
    if isinstance(v, list): return [norm(x) for x in v]
    if v is None: return None
    s = str(v).strip()
    try:
        return str(Fraction(s))
    except Exception:
        return s

n_correct=0; n_lenient=0; lenient_by_fam=collections.Counter()
strict_fail_lenient_ok=collections.Counter()
for r in recs:
    resp=parse_json(r["response"]); gold=parse_json(gold_by_id[r["id"]]["gold_response"])
    if resp is None or gold is None: continue
    if r["correct"]: n_correct+=1; continue
    ok = (resp.get("status")==gold.get("status") and norm(resp.get("facts"))==norm(gold.get("facts")) and norm(resp.get("answer"))==norm(gold.get("answer")))
    # note: exact grader also requires exact key sets and explanation? explanation not compared per problem statement (status, facts, answer). Schema requires exactly keys.
    ok = ok and set(resp.keys())=={"status","answer","facts","explanation"}
    if ok:
        n_lenient+=1; lenient_by_fam[r["family"]]+=1; strict_fail_lenient_ok[r["failure"]]+=1

print("strict correct:", n_correct, "lenient correct:", n_lenient, "total:", len(recs))
print("lenient gains by family:", dict(lenient_by_fam))
print("lenient gains by original failure:", dict(strict_fail_lenient_ok))
```