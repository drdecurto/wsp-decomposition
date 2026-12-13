```python
# Hypothesis: count how many failures would become fully correct if (a) answer decimals were replaced by exact gold rationals, or (b) facts were replaced by gold facts, keeping other fields as generated.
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

def ans_close(ra, ga, tol):
    if not (isinstance(ra,dict) and isinstance(ga,dict) and set(ra)==set(ga)): return False
    for k in ga:
        fm, fg = try_frac(ra[k]), try_frac(ga[k])
        if fm is None or fg is None: return False
        try: rel = abs(float(fm)-float(fg))/max(abs(float(fg)),1e-30)
        except Exception: return False
        if rel > tol: return False
    return True

def ans_equal_frac(ra, ga):
    if not (isinstance(ra,dict) and isinstance(ga,dict) and set(ra)==set(ga)): return False
    return all(try_frac(ra[k])==try_frac(ga[k]) and try_frac(ga[k]) is not None for k in ga)

n_correct=0; n_fixfmt=0; n_fixfacts=0; n_fixboth=0
byfam_fixfmt=collections.Counter(); byfam_fixfacts=collections.Counter()
for r in recs:
    resp = parse_json(r["response"]); gold = parse_json(gold_by_id[r["id"]]["gold_response"])
    if resp is None or gold is None: continue
    ok_status = resp.get("status")==gold.get("status")
    ok_facts = resp.get("facts")==gold.get("facts")
    ok_ans_exact = ans_equal_frac(resp.get("answer"), gold.get("answer"))
    ok_ans_close = ans_close(resp.get("answer"), gold.get("answer"), 1e-3)
    if r["correct"]: n_correct+=1; continue
    # fix format: if answer close to gold at 1e-3 and status+facts ok
    if ok_status and ok_facts and ok_ans_close and not ok_ans_exact:
        n_fixfmt+=1; byfam_fixfmt[r["family"]]+=1
    # fix facts only
    if ok_status and ok_ans_exact and not ok_facts:
        n_fixfacts+=1; byfam_fixfacts[r["family"]]+=1
    # fix both
    if ok_status and ok_ans_close and not (ok_facts and ok_ans_exact):
        n_fixboth+=1

print("baseline correct:", n_correct, "=", n_correct/512)
print("would be correct if decimal-answer formatting fixed:", n_fixfmt, dict(byfam_fixfmt))
print("would be correct if facts fixed (answer already exact):", n_fixfacts, dict(byfam_fixfacts))
print("upper bound fix both:", n_fixboth)

# also: cases where facts differ only by a known transformation (x+y= total)? count
n_facts_formula=0
for r in recs:
    if r["failure"]!="wrong_facts": continue
    resp = parse_json(r["response"]); gold = parse_json(gold_by_id[r["id"]]["gold_response"])
    if not resp or not gold: continue
    rf,gf=resp.get("facts"),gold.get("facts")
    if isinstance(rf,dict) and isinstance(gf,dict) and set(rf)==set(gf):
        bad=[k for k in gf if rf[k]!=gf[k]]
        if bad and all(("=" in str(rf[k]) or "+" in str(rf[k]) or str(rf[k]) in ("real","nonnegative","real, nonnegative")) for k in bad):
            n_facts_formula+=1
print("wrong_facts with expression/domain-like diffs:", n_facts_formula)
```