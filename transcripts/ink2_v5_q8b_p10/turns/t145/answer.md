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
            return Fraction(s).limit_denominator(10**12)
        except Exception:
            return None

n_dec_approx = 0; n_close = 0; n_diff = 0; examples=[]
for r in rows:
    if r['failure'] != 'wrong_answer':
        continue
    g = json.loads(gold[r['id']]['gold_response'])
    try:
        p = json.loads(r['response'])
    except Exception:
        continue
    ga, pa = g.get('answer', {}), p.get('answer', {})
    if set(ga) != set(pa):
        continue
    allmatch = True; anydec=False
    for k, v in ga.items():
        fv = to_frac(pa[k]); fg = to_frac(v)
        if fv is None or fg is None:
            allmatch=False; break
        if fv != fg:
            allmatch=False
            break
        if '/' not in str(pa[k]):
            anydec=True
    if allmatch:
        n_dec_approx += 1
        if anydec: n_close += 1
print('wrong_answer with rational-equal answers:', n_dec_approx, 'of which non-fraction-format:', n_close)
```