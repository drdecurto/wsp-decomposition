```python
# Check whether facts values are unquoted numbers, and inspect example wrong_facts/wrong_status cases
import json, collections
from fractions import Fraction
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
base='$WSP_ROOT'
rows=[json.loads(l) for l in open(work+'/gen_1.jsonl')]
gold={}
for l in open(base+'/wsp/practice_v2/practice.jsonl'):
    r=json.loads(l); gold[r['id']]=r
unq_facts=collections.Counter(); unq_ans=collections.Counter()
for r in rows:
    try: out=json.loads(r['response'])
    except: continue
    of=out.get('facts'); oa=out.get('answer')
    if isinstance(of,dict):
        for k,v in of.items():
            unq_facts[type(v).__name__]+=1
    if isinstance(oa,dict):
        for k,v in oa.items():
            unq_ans[type(v).__name__]+=1
print('facts types', unq_facts)
print('answer types', unq_ans)
# wrong_facts examples with numeric equal but string mismatch
n=0
for r in rows:
    if r['failure']!='wrong_facts': continue
    g=json.loads(gold[r['id']]['gold_response']); out=json.loads(r['response'])
    gf=g.get('facts',{}); of=out.get('facts',{})
    if set(gf)!=set(of): 
        print('KEYDIFF', {k:of.get(k) for k in set(gf)|set(of)}, 'gold', gf)
        n+=1; 
        if n>=5: break
        continue
    ok=True
    for k in gf:
        a,b=gf[k],of[k]
        if a is None or b is None:
            if a!=b: ok=False
            continue
        try:
            if Fraction(str(a))!=Fraction(str(b)): ok=False
        except: ok=False
    if ok:
        print('VALMISMATCH', {k:(gf[k],of[k]) for k in gf})
        n+=1
        if n>=10: break
# status failures by view
sc=collections.Counter((r['view'], r['expected_status']) for r in rows if r['failure']=='wrong_status')
print(sc)
```