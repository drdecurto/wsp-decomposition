```python
import json, re
from fractions import Fraction
rows=[json.loads(l) for l in open('gen_1.jsonl')]
prac={r['id']:r for r in (json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'))}
wa=[r for r in rows if r['failure']=='wrong_answer']
print('wrong_answer', len(wa))
num_eq=0; fmt_only=0; other=0
for r in wa:
    try:
        gold=json.loads(prac[r['id']]['gold_response'])
        ga=gold['answer']; 
        resp=json.loads(r['response'])
        ra=resp.get('answer',{})
    except Exception as e:
        other+=1; continue
    if list(ga.keys())!=list(ra.keys()):
        other+=1; continue
    ok=True; alleq=True
    for k in ga:
        try:
            gv=Fraction(str(ga[k])); rv=Fraction(str(ra[k]))
            if gv!=rv: alleq=False
        except Exception:
            alleq=False
    if alleq: num_eq+=1
    else: other+=1
print('wrong_answer but numerically equal to gold:', num_eq, 'other:', other)
```