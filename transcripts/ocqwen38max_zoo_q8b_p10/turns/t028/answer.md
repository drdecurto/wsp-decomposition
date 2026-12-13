```python
import json, collections
from fractions import Fraction
p_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = {json.loads(l)["id"]: json.loads(l) for l in open(p_path)}
recs = [json.loads(l) for l in open("$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work/gen_1.jsonl")]

def num(s):
    try: return float(Fraction(str(s)))
    except:
        try: return float(s)
        except: return None

# Among all records: potential accuracy gains
tot = len(recs)
already_ok = 0
status_bad = 0
facts_bad = 0
ans_types = collections.Counter()
recoverable = 0   # everything right except answer format/rounding within 0.5%
correct_if_format = 0
for r in recs:
    gold = json.loads(rows[r["id"]]["gold_response"])
    if r["correct"]:
        already_ok += 1; continue
    try: resp = json.loads(r["response"])
    except: ans_types["unparseable"]+=1; continue
    if not (set(resp.keys())=={"status","answer","facts","explanation"}): ans_types["keys_bad"]+=1; continue
    if resp.get("status")!=gold["status"]: status_bad+=1; continue
    if resp.get("facts")!=gold.get("facts"): facts_bad+=1; continue
    ga, ra = gold["answer"], resp.get("answer",{})
    if gold["status"]!="solved":
        ans_types["nonsolved_extra_fail"]+=1; continue
    if set(ga)!=set(ra): ans_types["answer_keys_bad"]+=1; continue
    # facts ok, status ok; compare answer
    within = True; exact = True
    for k in ga:
        g,p = num(ga[k]), num(ra[k])
        if g is None or p is None: within=False; exact=False; break
        if abs(g-p) > max(1e-9, 5e-3*max(1,abs(g))): within=False
        if str(ga[k])!=str(ra[k]): exact=False
    if exact: ans_types["exact_but_other_fail"]+=1
    elif within: ans_types["format_fixable"]+=1; correct_if_format+=1
    else: ans_types["value_wrong"]+=1

print("total", tot, "already_ok", already_ok)
for k,v in ans_types.most_common(): print(f"{v:4d} {k}")
print("status_bad", status_bad, "facts_bad", facts_bad)
print("accuracy now", already_ok/tot)
print("accuracy if all 'format_fixable' recovered:", (already_ok+correct_if_format)/tot)
```