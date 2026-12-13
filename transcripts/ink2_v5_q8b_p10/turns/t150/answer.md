```python
import json
rows = [json.loads(l) for l in open('gen_1.jsonl')]
gold = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    gold[r['id']] = r
# Focus: how often does model produce '?' for null facts, or un-normalized domain
import re
cnt = Counter() if False else {}
from collections import Counter
c = Counter()
for r in rows:
    if r['failure'] != 'wrong_facts':
        continue
    g = json.loads(gold[r['id']]['gold_response'])
    p = json.loads(r['response'])
    gf, pf = g.get('facts', {}), p.get('facts', {})
    for k, v in gf.items():
        pv = pf.get(k, '<MISSING>')
        if pv == v:
            continue
        tag = None
        if v is None and pv == '?':
            tag = 'null_as_question_mark'
        elif isinstance(pv, str) and isinstance(v, str) and ('+' in pv or '=' in pv):
            tag = 'expr_instead_of_value'
        elif isinstance(v, str) and '/' in v and pv == str(float(0)) or False:
            tag = 'x'
        else:
            # numeric equality as rationals?
            try:
                from fractions import Fraction
                if Fraction(str(pv)) == Fraction(str(v)):
                    tag = 'rational_equal_diff_format'
            except Exception:
                pass
            if tag is None:
                tag = 'other'
        c[tag] += 1
print(c)
```