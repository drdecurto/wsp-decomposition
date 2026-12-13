```python
# Hypothesis: most wrong_answer failures are format-only (model emits correct value as decimal, gold wants exact rational "p/q").
import json, collections
from fractions import Fraction
from decimal import Decimal
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
PR=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
PM={r['id']:r for r in PR}
# gold answer formats
fmts=collections.Counter()
for r in PR[:4000]:
    g=json.loads(r['gold_response'])
    for v in (g.get('answer') or {}).values():
        s=str(v)
        if '/' in s: fmts['p/q' if s.split('/')[1]!='1' else 'p/1']+=1
        elif s.lstrip('-').isdigit(): fmts['int']+=1
        else: fmts['other:'+s[:10]]+=1
print('gold answer formats:', dict(fmts))
def parsev(v):
    s=str(v).strip().strip('"')
    try:
        if '/' in s: return Fraction(s)
        return Fraction(Decimal(s))
    except Exception: return None
for f in ['gen_1.jsonl','gen_3.jsonl','gen_4.jsonl']:
    rows=[json.loads(l) for l in open(W+'/'+f)]
    wa=[r for r in rows if r['failure']=='wrong_answer']
    cat=collections.Counter(); details=[]
    for r in wa:
        g=json.loads(PM[r['id']]['gold_response']); 
        try: m=json.loads(r['response'])
        except Exception: m={}
        gv=g.get('answer') or {}; mv=m.get('answer') or {}
        if set(gv)!=set(mv): cat['key_mismatch']+=1; continue
        ok=True; exact=False; close=False
        for k in gv:
            a=parsev(gv[k]); b=parsev(mv[k])
            if a is None or b is None or a!=b: ok=False
            if a is not None and b is not None and abs(float(a)-float(b))<=1e-6*max(1,abs(float(a))): close=True
            if a is not None and b is not None and a==b: exact=True
        if ok: cat['exact_eq']+=1
        elif close: cat['FORMAT_ONLY(close)']+=1; details.append(r)
        else: cat['value_wrong']+=1
    print(f, 'wrong_answer n=',len(wa), dict(cat))
```