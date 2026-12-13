```python
# Hypothesis: many "wrong_value" answers are actually decimals of the exact rational; quantify the recoverable fraction-format upper bound by family.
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

def try_frac(x):
    if isinstance(x,(int,float)):
        try: return Fraction(x)
        except Exception: return None
    if isinstance(x,str):
        try: return Fraction(x.strip())
        except Exception: return None
    return None

cls = collections.Counter()
byfam = collections.defaultdict(collections.Counter)

for r in recs:
    resp = parse_json(r["response"])
    gold = parse_json(gold_by_id[r["id"]]["gold_response"])
    fam = r["family"]
    if r["correct"]:
        cls["correct"] += 1; byfam[fam]["correct"] += 1; continue
    if resp is None or gold is None or r["failure"] not in ("wrong_answer",):
        cls[r["failure"]] += 1; byfam[fam][r["failure"]] += 1; continue
    ra, ga = resp.get("answer"), gold.get("answer")
    if not (isinstance(ra,dict) and isinstance(ga,dict) and set(ra)==set(ga)):
        cls["ans_struct"] += 1; byfam[fam]["ans_struct"] += 1; continue
    # classify per-answer: all keys numerically equal at float precision -> decimal_of_correct
    kinds=[]
    for k in ga:
        fm, fg = try_frac(ra[k]), try_frac(ga[k])
        if fm is None or fg is None:
            kinds.append("expr" if any(c in str(ra[k]) for c in "*/+-") else "nonnum")
        elif fm == fg:
            kinds.append("equal_strdiff")
        else:
            try:
                diff = abs(float(fm)-float(fg))/max(abs(float(fg)),1e-30)
            except Exception:
                diff = float("inf")
            if diff < 1e-6: kinds.append("decimal_exact")
            elif diff < 1e-3: kinds.append("decimal_round")
            else: kinds.append("wrong_math")
    kind = kinds[0] if len(set(kinds))==1 else ",".join(sorted(set(kinds)))
    cls[kind] += 1; byfam[fam][kind] += 1

print("Overall:", dict(cls))
print()
for fam in sorted(byfam):
    total = sum(byfam[fam].values())
    print(f"{fam}: n={total}")
    for k,v in sorted(byfam[fam].items(), key=lambda x:-x[1]):
        print(f"   {k}: {v}")
```