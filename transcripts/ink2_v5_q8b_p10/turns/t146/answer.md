```python
import json
from fractions import Fraction
rows = [json.loads(l) for l in open('gen_1.jsonl')]
gold = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    gold[r['id']] = r

def to_frac(s):
    s = str(s).strip()
    try:
        return Fraction(s)
    except Exception:
        try:
            return Fraction(s).limit_denominator(10**15)
        except Exception:
            return None

n_frac_eq = 0
near = []
for r in rows:
    if r['failure'] != 'wrong_answer':
        continue
    g = json.loads(gold[r['id']]['gold_response'])
    p = json.loads(r['response'])
    ga, pa = g.get('answer', {}), p.get('answer', {})
    if set(ga) != set(pa):
        continue
    ok = True
    for k, v in ga.items():
        fv = to_frac(pa[k]); fg = to_frac(v)
        if fv is None or fg is None or fv != fg:
            ok = False; break
    if ok:
        n_frac_eq += 1
print('rational-equal:', n_frac_eq)
```