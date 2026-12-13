```python
# Quantify: how often does answer fail only due to decimal-vs-fraction? Check grader-relevant exact string vs numeric equality
import json, os, re, sympy as sp
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
rows = [json.loads(l) for l in open(os.path.join(wd, 'gen_1.jsonl'))]
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        d = json.loads(line)
        gold[d['id']] = d
def rat(s):
    try:
        return sp.Rational(str(s).strip())
    except Exception:
        try:
            return sp.Rational(str(s)).limit_denominator(10**12)
        except Exception:
            return None
n_dec_fail = 0; n_true_wrong = 0; unparsed = 0
dec_examples = []
for r in rows:
    if r['failure'] != 'wrong_answer':
        continue
    g = json.loads(gold[r['id']]['gold_response'])
    try:
        resp = json.loads(r['response'])
    except Exception:
        unparsed += 1; continue
    ga, ra = g.get('answer', {}), resp.get('answer', {})
    if set(ga) != set(ra):
        n_true_wrong += 1; continue
    ok_all = True
    for k in ga:
        a, b = rat(ra[k]), rat(ga[k])
        if a is None or b is None or a != b:
            ok_all = False; break
    if ok_all:
        n_dec_fail += 1
        if len(dec_examples) < 8: dec_examples.append((r['id'], ra, ga))
    else:
        n_true_wrong += 1
print('answer-equal-but-marked-wrong:', n_dec_fail, ' true numeric wrong:', n_true_wrong, ' unparsed:', unparsed)
for e in dec_examples: print(e)
```