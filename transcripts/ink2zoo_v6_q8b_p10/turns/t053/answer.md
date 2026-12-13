```python
# Hypothesis: dominant failure = exact-rational format mismatch (model outputs decimals, gold wants 'p/q'). Quantify it.
import json, re
from fractions import Fraction
rows = [json.loads(l) for l in open('gen_1.jsonl')]
ids = {r['id'] for r in rows}
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line)
        if r['id'] in ids:
            gold[r['id']] = r
        if len(gold) == len(ids): break

def parse_model_answer(resp):
    try:
        j = json.loads(resp)
        return j.get('answer', {})
    except Exception:
        return None

def frac(s):
    try:
        return Fraction(s)
    except Exception:
        try:
            return Fraction(str(float(s))).limit_denominator(10**9)
        except Exception:
            return None

equal_value = 0; total_wrong = 0
for r in rows:
    if r['failure'] != 'wrong_answer': continue
    g = gold[r['id']]
    gj = json.loads(g['gold_response'])
    ga = gj.get('answer', {})
    ma = parse_model_answer(r['response'])
    total_wrong += 1
    ok = ma is not None and set(ma) == set(ga) and all(frac(str(ma[k])) == frac(str(ga[k])) for k in ga)
    if ok: equal_value += 1
print('wrong_answer rows where value matches gold but format differs:', equal_value, '/', total_wrong)
```