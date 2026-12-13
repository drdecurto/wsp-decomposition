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
        return None

wf = [r for r in rows if r['failure'] == 'wrong_facts']
ans_ok = 0; ans_bad = 0
for r in wf:
    g = json.loads(gold[r['id']]['gold_response'])
    p = json.loads(r['response'])
    ga, pa = g.get('answer', {}), p.get('answer', {})
    ok = set(ga) == set(pa)
    if ok:
        for k, v in ga.items():
            fv, fg = to_frac(pa[k]), to_frac(v)
            if fv is None or fg is None or fv != fg:
                ok = False; break
    if ok: ans_ok += 1
    else: ans_bad += 1
print('wrong_facts: answer correct', ans_ok, 'answer wrong', ans_bad)
```