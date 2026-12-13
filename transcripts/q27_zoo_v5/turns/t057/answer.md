

Status errors are concentrated in **boundary** (the model confuses needs_clarification/infeasible/unbounded and over‑solves) plus a few spurious needs_clarification — a comprehension issue, only 27 cases, not the main lever. The dominant issue remains **genuinely‑wrong math**, especially on families where the model is at ~0% (mean, variance, product, energy — which map to the test's compound‑interest/statistics flavor). Let me read concrete hard‑family failures to find a *mechanistic, targetable* math error before choosing my final lever.

```python
import os, json, pickle
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
gold=pickle.load(open(WORK+"/gold_by_id.pkl","rb"))
rows=[json.loads(l) for l in open(WORK+"/gen_1.jsonl")]
def j(s):
    try: return json.loads(s)
    except: return None
want=['mean','variance','product','energy']
for f in want:
    ex=[r for r in rows if r['family']==f][:2]
    print("\n========== FAMILY %s (%d in baseline) =========="%(f,len([r for r in rows if r['family']==f])))
    for r in ex:
        g=json.loads(gold[r['id']]['gold_response']); m=j(r['response'])
        print("  -- %s %s %s  fail=%s"%(r['id'][:8],r['view'],r['language'],r['failure']))
        print("     WORLD:", json.dumps(gold[r['id']].get('world'))[:160])
        print("     GOLD ans:", json.dumps(g.get('answer')), " status:", g.get('status'))
        print("     MODEL ans:", json.dumps(m.get('answer')) if m else None, " status:", m.get('status') if m else '<unparse>')
        print("     MODEL resp:", (r['response'][:200]).replace(chr(10),' '))
```