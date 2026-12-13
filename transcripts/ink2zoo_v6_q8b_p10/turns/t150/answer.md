```python
import json, collections
import numpy as np

rows = [json.loads(l) for l in open('gen_2_s4.jsonl')]
dec=0; rat=0; other=0
for r in rows:
    if r.get('failure')=='invalid_json': continue
    try:
        o=json.loads(r['response']); a=o.get('answer') or {}
        for k,v in a.items():
            s=str(v)
            if '/' in s: rat+=1
            elif any(c in s for c in '.eE'): dec+=1
            else: other+=1
    except Exception:
        pass
print('s4 decimals:',dec,'rationals:',rat,'other:',other)
print(collections.Counter(r['failure'] for r in rows))
# decimal-approx-mismatch count in s4
import sympy as sp
pract = {}
for line in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r=json.loads(line); pract[r['id']]=r
approx=0; tot=0
for r in rows:
    if r.get('failure')!='wrong_answer': continue
    tot+=1
    g=json.loads(pract[r['id']]['gold_response']); m=json.loads(r['response'])
    ga, ra = g.get('answer'), m.get('answer')
    if not ga or not ra or set(ga)!=set(ra): continue
    ok=True
    for k in ga:
        try:
            gq=sp.Rational(str(ga[k])); rq=sp.Rational(str(ra[k]))
        except Exception:
            try: rq=sp.Rational(str(float(ra[k])))
            except Exception: rq=None
            gq=sp.Rational(str(ga[k])) if ga[k] is not None else None
        if gq is None or rq is None: continue
        if abs(float(gq)-float(rq))<1e-6*max(1,abs(float(gq))): approx+=1 if k==list(ga)[0] else 0; break
print('remaining wrong_answer:', tot, 'of which decimal-approx:', approx)
```