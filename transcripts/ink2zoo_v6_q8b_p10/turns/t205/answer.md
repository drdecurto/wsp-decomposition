```python
import json
from fractions import Fraction
rows=[json.loads(l) for l in open('gen_1.jsonl')]
prac={r['id']:r for r in (json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'))}
wa=[r for r in rows if r['failure']=='wrong_answer']
approx=0; nexact=0; unparseable=0; notclose=0
for r in wa:
    gold=json.loads(prac[r['id']]['gold_response'])
    resp=json.loads(r['response'])
    ga=gold['answer']; ra=resp.get('answer',{})
    if list(ga.keys())!=list(ra.keys()): notclose+=1; continue
    ok=True
    for k in ga:
        try:
            gv=Fraction(str(ga[k])); rv=Fraction(str(ra[k]))
        except Exception:
            unparseable+=1; ok=False; break
        if gv==rv: nexact+=1; ok=False; break
        if abs(float(gv)-float(rv))/max(1.0,abs(float(gv))) < 1e-3:
            approx+=1; ok=False; break
        else:
            notclose+=1; ok=False; break
print('approx', approx, 'notclose', notclose, 'nexact', nexact, 'unparseable', unparseable)
```