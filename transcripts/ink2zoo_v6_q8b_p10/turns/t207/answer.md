```python
import json, collections
from fractions import Fraction
rows=[json.loads(l) for l in open('gen_1.jsonl')]
prac={r['id']:r for r in (json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'))}
wa=[r for r in rows if r['failure']=='wrong_answer']
close=0; notclose=0
ex=[]
for r in wa:
    gold=json.loads(prac[r['id']]['gold_response']); resp=json.loads(r['response'])
    ga=gold['answer']; ra=resp.get('answer',{})
    if list(ga.keys())!=list(ra.keys()): notclose+=1; continue
    allclose=True
    for k in ga:
        try:
            gv=float(Fraction(str(ga[k]))); rv=float(Fraction(str(ra[k])))
            if abs(gv-rv)/max(1e-9,abs(gv))>1e-2: allclose=False
        except Exception:
            allclose=False
    if allclose: close+=1
    else: notclose+=1; ex.append((r['family'],list(ra.values()),list(ga.values())))
print('close(within 1%)', close, 'notclose', notclose)
for e in ex[:15]: print(e)
```