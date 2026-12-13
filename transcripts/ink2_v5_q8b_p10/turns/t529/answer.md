```python
import json, os
from fractions import Fraction
wd = os.getcwd()
rows = [json.loads(l) for l in open(wd + '/gen_1.jsonl')]
practice = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    d = json.loads(l)
    practice[d['id']] = d

def parse_rat(s):
    s = str(s).strip()
    try:
        return Fraction(s)
    except Exception:
        try:
            return Fraction(str(float(s)))
        except Exception:
            return None

eq = 0; ne = 0; unparsed = 0
examples = []
for r in rows:
    if r['failure'] != 'wrong_answer':
        continue
    try:
        resp = json.loads(r['response'])
        gold = json.loads(practice[r['id']]['gold_response'])
        ra, ga = resp.get('answer', {}), gold.get('answer', {})
    except Exception:
        unparsed += 1
        continue
    ok = True
    for k, v in ga.items():
        mv = ra.get(k)
        if parse_rat(mv) != parse_rat(v):
            ok = False
            break
    if ok:
        eq += 1
        examples.append(r['id'])
    else:
        ne += 1
print('wrong_answer but equal as rationals:', eq, 'different:', ne, 'unparsed:', unparsed)
print(examples[:10])
```