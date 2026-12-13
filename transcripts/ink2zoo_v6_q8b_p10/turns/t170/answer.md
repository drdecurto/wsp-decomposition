```python
import json, re
# check: among decimal-answer wrong_answer cases, does the decimal match gold as rational?
from sympy import Rational, Float
ids = [json.loads(l)['id'] for l in open('gen_2_original.jsonl')]
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        d = json.loads(line)
        if d['id'] in set(ids): gold[d['id']] = d
orig_lines = {json.loads(l)['id']: json.loads(l) for l in open('gen_2_original.jsonl')}
match=0; mismatch=0
for i in ids:
    d = orig_lines[i]
    if d['failure']!='wrong_answer': continue
    try: r = json.loads(d['response'])
    except Exception: continue
    ans = r.get('answer') or {}
    g = json.loads(gold[i]['gold_response']).get('answer') or {}
    ok = True
    if set(ans)!=set(g): ok=False
    else:
        for k in g:
            try:
                if abs(float(Rational(str(ans[k]))) - float(Rational(str(g[k])))) > 1e-6: ok=False
            except Exception: ok=False
    if ok: match+=1
    else: mismatch+=1
print('wrong_answer but numerically-close-to-gold:', match, 'mismatch:', mismatch)
```