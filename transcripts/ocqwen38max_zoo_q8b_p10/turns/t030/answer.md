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

def facts_type_fix(gf, rf):
    if gf == rf: return True
    if rf is None or gf is None: return False
    if set(gf)!=set(rf): return False
    for k in gf:
        if gf[k] is None and rf[k] is None: continue
        if gf[k] is None or rf[k] is None: return False
        if str(gf[k]) != str(rf[k]): return False
    return True

n = len(recs)
fixable = 0
cats = collections.Counter()
for r in recs:
    gold = json.loads(rows[r["id"]]["gold_response"])
    if r["correct"]: fixable+=1; cats["already"]+=1; continue
    try: resp = json.loads(r["response"])
    except: cats["unparseable"]+=1; continue
    if set(resp.keys())!={"status","answer","facts","explanation"}: cats["keys_bad"]+=1; continue
    if resp.get("status")!=gold["status"]: cats["status_bad"]+=1; continue
    if not facts_type_fix(gold.get("facts"), resp.get("facts")): cats["facts_bad"]+=1; continue
    ga, ra = gold["answer"], resp.get("answer",{})
    if gold["status"]!="solved":
        if ra == {} or ra==gold["answer"]: fixable+=1; cats["fixed_nonsolved"]+=1
        else: cats["nonsolved_ans_bad"]+=1
        continue
    if set(ga)!=set(ra): cats["ans_keys_bad"]+=1; continue
    ok = True
    for k in ga:
        g,p = num(ga[k]), num(ra[k])
        if g is None or p is None or abs(g-p) > max(1e-9, 5e-3*max(1,abs(g))):
            ok=False; break
    if ok: fixable+=1; cats["fixed_answer"]+=1
    else: cats["answer_value_bad"]+=1

print("format-only fixable:", fixable, "=", round(fixable/n,3))
for k,v in cats.most_common(): print(f"{v:4d} {k}")
```