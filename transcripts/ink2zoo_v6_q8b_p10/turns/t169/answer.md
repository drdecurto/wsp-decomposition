```python
import json
# what do wrong_answer responses look like: decimal answers vs gold rationals?
from sympy import Rational, nsimplify
import re
ids = [json.loads(l)['id'] for l in open('gen_2_original.jsonl')]
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        d = json.loads(line)
        if d['id'] in set(ids): gold[d['id']] = d
orig_lines = {json.loads(l)['id']: json.loads(l) for l in open('gen_2_original.jsonl')}
dec=0; rat=0; unparse=0
for i in ids:
    d = orig_lines[i]
    if d['failure']!='wrong_answer': continue
    try:
        r = json.loads(d['response'])
        ans = r.get('answer')
    except Exception:
        unparse+=1; continue
    vals = list(ans.values()) if isinstance(ans, dict) else []
    if any(re.fullmatch(r'-?\d+\.\d+', str(v)) for v in vals): dec+=1
    else: rat+=1
print('wrong_answer with decimal:', dec, 'rational:', rat, 'unparseable:', unparse)
# gold answers are rationals; decimal approximations count wrong
```