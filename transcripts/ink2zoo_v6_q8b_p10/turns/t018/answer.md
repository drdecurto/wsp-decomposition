```python
import json
from fractions import Fraction
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={r['id']: r for r in [json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]}
wa=[r for r in rows if r['failure']=='wrong_answer']
approx=0; diff=0
examples=[]
for r in wa:
    p=json.loads(r['response']); g=json.loads(gold[r['id']]['gold_response'])
    ok=True; close=True
    for k,v in g['answer'].items():
        pv=p['answer'].get(k)
        try:
            gf=Fraction(str(v)); pf=Fraction(str(pv))
            if gf!=pf:
                ok=False
                if abs(float(gf)-float(pf))/max(1.0,abs(float(gf))) > 0.01: close=False
        except Exception:
            ok=False; close=False
    if ok: approx+=1
    elif close: approx+=1  # decimal approx within 1%
    else: diff+=1; examples.append((r,p,g))
print('within 1% (decimal approx of right value):', approx, 'truly different:', diff)
for r,p,g in examples[:5]:
    print(r['family'], r['view'], r['language'], 'pred', p['answer'], 'gold', g['answer'])
```