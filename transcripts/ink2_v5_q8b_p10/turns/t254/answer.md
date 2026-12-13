```python
import json
from fractions import Fraction
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    prac[r['id']] = r
rows = [json.loads(l) for l in open('gen_1.jsonl')]

def to_frac(v):
    if isinstance(v, (int, float)):
        try:
            return Fraction(v).limit_denominator(10**12)
        except Exception:
            return None
    s = str(v).strip()
    try:
        if '/' in s:
            a, b = s.split('/', 1)
            return Fraction(int(a.strip()), int(b.strip()))
        return Fraction(s)
    except Exception:
        return None

cnt = {'approx_equal':0, 'different':0, 'parse_fail':0}
approx_examples = []
for r in rows:
    if r['failure'] != 'wrong_answer':
        continue
    p = prac[r['id']]
    g = json.loads(p['gold_response'])['answer']
    try:
        m = json.loads(r['response']).get('answer', {})
    except Exception:
        cnt['parse_fail'] += 1
        continue
    ok = True
    approx = True
    for k, gv in g.items():
        gf = to_frac(gv)
        mv = m.get(k)
        mf = to_frac(mv) if mv is not None else None
        if mf is None:
            ok = False; approx = False; break
        if mf == gf:
            continue
        # approx equal within 1e-6 relative?
        if gf != 0 and abs(float(mf) - float(gf)) / abs(float(gf)) < 1e-6:
            continue
        approx = False
        ok = False
        break
    if approx:
        cnt['approx_equal'] += 1
        approx_examples.append(r['id'])
    else:
        cnt['different'] += 1
print(cnt)
print(approx_examples[:20])
```