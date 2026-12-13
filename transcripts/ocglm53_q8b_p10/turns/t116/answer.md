```python
# Hypothesis: wrong_answer dominates; check whether it's arithmetic or format (decimal vs fraction) mismatch.
import json, collections, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
rows=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
P={r['id']:r for r in PRACTICE} if 'PRACTICE' in dir() else None
if PRACTICE is None:
    PRACTICE=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
PM={r['id']:r for r in PRACTICE}
print(PRACTICE[0]['gold_response'][:300])
wa=[r for r in rows if r['failure']=='wrong_answer']
print('n wrong_answer', len(wa))
for r in wa[:6]:
    g=PM[r['id']]['gold_response']; m=r['response']
    import re
    ga=json.loads(g); 
    try: ma=json.loads(m)
    except: ma={}
    print('---', r['family'], r['view'], r['language'])
    print(' gold ans:', ga.get('answer'), ' expl:', ga.get('explanation')[:80])
    print(' model ans:', str(ma.get('answer'))[:120])
```