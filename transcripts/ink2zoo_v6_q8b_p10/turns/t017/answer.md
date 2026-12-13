```python
import json, re, collections
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={r['id']: r for r in [json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]}
fails=[r for r in rows if not r['correct']]
def parse(resp):
    try: return json.loads(resp)
    except Exception: return None
wa=[r for r in fails if r['failure']=='wrong_answer']
fmt=0; wrongval=0; unparsable=0
for r in wa:
    p=parse(r['response']); g=parse(gold[r['id']]['gold_response'])
    if not p or not g: unparsable+=1; continue
    pa=p.get('answer',{}); ga=g.get('answer',{})
    # check if gold values are rational strings and pred is decimal
    same=True
    for k,v in ga.items():
        pv=pa.get(k)
        from fractions import Fraction
        try:
            gf=Fraction(str(v)); pf=Fraction(str(pv))
            if gf!=pf: same=False
        except Exception:
            same=False
    if same: fmt+=1
    else: wrongval+=1
print('wrong_answer: total', len(wa), 'same-value-but-format', fmt, 'actually-different', wrongval, 'unparsable', unparsable)
```