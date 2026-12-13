

The mined competence direction is a **weak/unreliable lever**: on a representative set (sweep2, like the real test mix) it's ≈0 at a=1 and net-negative at moderate strength. I should not build my final edit on it. Let me pivot to the **contract** levers (explicitly in scope) and find a systematic, localizable pattern in wrong_status / wrong_facts / format.

```python
import os, json, pickle
from collections import Counter, defaultdict
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
gold=pickle.load(open(WORK+"/gold_by_id.pkl","rb"))
rows=[json.loads(l) for l in open(WORK+"/gen_1.jsonl")]
TESTV={'base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual'}
def j(s):
    try: return json.loads(s)
    except: return None
# wrong_status: confusion matrix expected vs model, by view
print("== WRONG_STATUS confusion (expected -> model) ==")
cs=defaultdict(Counter)
for r in rows:
    if r.get('view') in TESTV and r.get('failure')=='wrong_status':
        m=j(r.get('response',''))
        ms = m.get('status') if m else '<unparse>'
        cs[r.get('expected_status')][ms]+=1
for e,m in cs.items():
    print("  expected=%s ->"%e, dict(m))
# expected_status by view overall (what SHOULD each view be?)
es=view=defaultdict(Counter)
for r in rows:
    if r.get('view') in TESTV: es[r['view']][r['expected_status']]+=1
print("\nexpected_status by view:", {k:dict(v) for k,v in es.items()})
# model status by view (actual, on all test-view)
msb=defaultdict(Counter)
for r in rows:
    if r.get('view') in TESTV:
        m=j(r.get('response','')); msb[r['view']][m.get('status') if m else '<unparse>']+=1
print("\nmodel status by view:")
for v in sorted(msb): print("  %-18s"%v, dict(msb[v]))
```