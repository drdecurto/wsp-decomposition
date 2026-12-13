```python
# Summarize failure distribution and check 'apparently equal but wrong' cases
import json, os, collections, re
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
rows = [json.loads(l) for l in open(os.path.join(wd, 'gen_1.jsonl'))]
fail = collections.Counter(r['failure'] for r in rows)
print(fail)
# check near-equal answers: parse gold from practice.jsonl
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        d = json.loads(line)
        gold[d['id']] = d
print('gold loaded', len(gold))
# sample some wrong_answer rows where answer value numerically close to gold
import sympy as sp
def parse_rat(s):
    try:
        return sp.Rational(str(s))
    except Exception:
        try:
            return sp.Rational(str(float(s)))
        except Exception:
            return None
n_close = 0; examples = []
for r in rows:
    if r['failure'] != 'wrong_answer':
        continue
    g = json.loads(gold[r['id']]['gold_response'])
    try:
        resp = json.loads(r['response'])
    except Exception:
        continue
    ra = resp.get('answer', {}); ga = g.get('answer', {})
    if not isinstance(ra, dict) or not isinstance(ga, dict):
        continue
    if set(ra) != set(ga):
        continue
    close = True
    for k in ga:
        a = parse_rat(ra[k]); b = parse_rat(ga[k])
        if a is None or b is None:
            close = False; break
        if a != b:
            if abs(float(a - b)) > 1e-6:
                close = False; break
    if close:
        n_close += 1
        if len(examples) < 5:
            examples.append((r['id'], ra, ga))
print('near-equal wrong_answer:', n_close)
for e in examples:
    print(e)
```