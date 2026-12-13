```python
import json, re
from fractions import Fraction
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    prac[r['id']] = r
rows = [json.loads(l) for l in open('gen_1.jsonl')]

def to_frac(v):
    if v is None: return None
    if isinstance(v, (int,float)):
        return Fraction(v).limit_denominator(10**15)
    s = str(v).strip()
    try:
        if '/' in s:
            a,b = s.split('/',1); return Fraction(int(a),int(b))
        return Fraction(s)
    except Exception:
        return None

hit = 0; tot = 0
for r in rows:
    if r['failure'] != 'wrong_answer': continue
    p = prac[r['id']]
    g = json.loads(p['gold_response'])['answer']
    try:
        m = json.loads(r['response'])
    except Exception:
        continue
    expl = m.get('explanation','')
    found_all = True
    for k,gv in g.items():
        gf = to_frac(gv)
        if gf is None: found_all=False; break
        dec = float(gf)
        pats = [f'{dec:.1f}', f'{dec:.2f}', f'{dec:.4f}', str(gv)]
        if not any(pat in expl for pat in pats):
            found_all = False; break
    tot += 1
    if found_all: hit += 1
print('explanation contains gold value:', hit, '/', tot)
```