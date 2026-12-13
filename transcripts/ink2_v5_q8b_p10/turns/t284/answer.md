```python
import os, json, re
from fractions import Fraction
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
idmap = {}
with open(prac) as f:
    for l in f:
        r = json.loads(l)
        idmap[r["id"]] = r
with open(W+"/gen_1.jsonl") as f:
    rows = [json.loads(l) for l in f]

def parse_json_loose(s):
    try:
        return json.loads(s)
    except Exception:
        return None

def num_eq(a, b):
    try:
        fa = Fraction(str(a)); fb = Fraction(str(b))
        return fa == fb
    except Exception:
        return str(a) == str(b)

nstats = {"exact_answer_right_status_facts":0}
mismatch = []
for r in rows:
    p = idmap[r['id']]
    gold = json.loads(p['gold_response'])
    out = parse_json_loose(r['response'])
    if out is None:
        continue
    stt = out.get('status'); facts = out.get('facts'); ans = out.get('answer')
    g_status = gold.get('status'); g_facts = gold.get('facts'); g_ans = gold.get('answer')
    # compare answer dicts
    ans_eq = False
    if isinstance(ans, dict) and isinstance(g_ans, dict) and set(ans)==set(g_ans):
        ans_eq = all(num_eq(ans[k], g_ans[k]) for k in ans)
    facts_eq = (facts == g_facts)
    if ans_eq and stt==g_status and facts_eq:
        nstats['exact_answer_right_status_facts'] += 1
    else:
        mismatch.append((r, gold, ans_eq, facts_eq, stt==g_status))
print(nstats)
print("mismatch rows:", len(mismatch))
```