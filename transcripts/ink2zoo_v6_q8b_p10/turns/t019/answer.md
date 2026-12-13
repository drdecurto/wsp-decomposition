```python
import json
from fractions import Fraction
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={r['id']: r for r in [json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]}
wa=[r for r in rows if r['failure']=='wrong_answer']
approx=0; different=0; unpars=0
for r in wa:
    p=json.loads(r['response']); g=json.loads(gold[r['id']]['gold_response'])
    allclose=True; allexact=True
    for k,v in g['answer'].items():
        pv=p['answer'].get(k)
        try:
            gf=Fraction(str(v)); pf=Fraction(str(pv))
            d=abs(float(gf)-float(pf))/max(1.0,abs(float(gf)))
            if gf!=pf: allexact=False
            if d>1e-3: allclose=False
        except Exception:
            allclose=False; allexact=False
    if allexact: approx+=1  # shouldn't happen
    elif allclose: approx+=1
    else: different+=1
print('decimal-approx-or-equal:', approx, 'different:', different)
```