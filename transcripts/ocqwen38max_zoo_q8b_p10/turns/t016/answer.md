```python
import json, collections
from fractions import Fraction

p_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = {json.loads(l)["id"]: json.loads(l) for l in open(p_path)}
recs = [json.loads(l) for l in open("$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work/gen_1.jsonl")]

def num(s):
    try:
        return float(Fraction(str(s)))
    except Exception:
        try:
            return float(s)
        except Exception:
            return None

cat = collections.Counter()
for r in recs:
    if r["failure"] != "wrong_answer": continue
    gold = json.loads(rows[r["id"]]["gold_response"])
    try:
        resp = json.loads(r["response"])
    except Exception:
        cat["unparseable"] += 1; continue
    if resp.get("status") != gold["status"] or gold["status"] != "solved":
        cat["other_status"] += 1; continue
    ga, ra = gold["answer"], resp.get("answer", {})
    if set(ga) != set(ra): cat["key_mismatch"] += 1; continue
    kinds = []
    for k in ga:
        g, p = num(ga[k]), num(ra[k])
        if g is None or p is None: kinds.append("nonnumeric"); continue
        if str(ga[k]) == str(ra[k]): kinds.append("exact")
        elif abs(g-p) <= 1e-12*max(1,abs(g)): kinds.append("numerically_equal")
        elif abs(g-p) <= max(1e-3, 1e-3*abs(g)): kinds.append("close_1e-3")
        else: kinds.append("wrong")
    cat[tuple(sorted(set(kinds)))] += 1
print("answer subcats (wrong_answer failures):")
for k,v in cat.most_common(): print(v, k)

# Now globally: of all solved-gold rows, how many would be correct if answer compared numerically (tolerance 1e-9)?
tot_solved = 0; exact = 0; numer = 0; statusok = 0
for r in recs:
    gold = json.loads(rows[r["id"]]["gold_response"])
    if gold["status"] != "solved": continue
    tot_solved += 1
    try: resp = json.loads(r["response"])
    except Exception: continue
    if resp.get("status") != "solved": continue
    if resp.get("facts") != gold.get("facts"): 
        facts_ok = False
    else:
        facts_ok = True
    ga, ra = gold["answer"], resp.get("answer", {})
    if set(ga) != set(ra): continue
    ok_exact = all(str(ga[k])==str(ra[k]) for k in ga)
    ok_num = all((num(ga[k]) is not None and num(ra[k]) is not None and abs(num(ga[k])-num(ra[k])) <= 1e-9*max(1,abs(num(ga[k])))) for k in ga)
    statusok += 1
    if facts_ok and ok_exact: exact += 1
    if facts_ok and ok_num: numer += 1
print(f"\nsolved-gold rows: {tot_solved}; got status right: {statusok}; fully correct(exact): {exact}; would-be-correct if numeric compare: {numer}")
```