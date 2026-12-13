```python
# Re-check exact-rational wrong answers and classify wrong_facts sub-modes
import json
from fractions import Fraction
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={json.loads(l)['id']: json.loads(l) for l in open(base)}
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl')]

# wrong_facts: classify
wf = [r for r in rows if r['failure']=='wrong_facts']
cats = {'prefix_eq':0, 'decimal_efficiency':0, 'unit_conv':0, 'other':0}
for r in wf:
    b=byid[r['id']];
    try:
        oj=json.loads(r['response']); gj=json.loads(b['gold_response'])
    except Exception:
        cats['other']+=1; continue
    ofats=oj.get('facts',{}); gfacts=gj['facts']
    keys=set(gfacts)
    if any(isinstance(v,str) and '=' in v for k,v in ofats.items() if k in gfacts): cats['prefix_eq']+=1
    elif 'efficiency' in keys and ofats.get('efficiency') in ('0.8','0.80','0.800'): cats['decimal_efficiency']+=1
    else: cats['other']+=1
print('wrong_facts total', len(wf), cats)

# per-view accuracy
from collections import Counter
viewc=Counter(); viewok=Counter()
for r in rows:
    viewc[r['view']]+=1
    if r['failure'] is None: viewok[r['view']]+=1
for v in sorted(viewc): print(v, viewok[v], '/', viewc[v])
```