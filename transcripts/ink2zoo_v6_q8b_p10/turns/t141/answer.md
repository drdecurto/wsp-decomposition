```python
import json
import sympy as sp

# Map id -> practice row
pract = {}
path = '$WSP_ROOT/wsp/practice_v2/practice.jsonl'
for line in open(path):
    r = json.loads(line)
    pract[r['id']] = r
print('practice rows', len(pract))

def parse_ans(resp):
    try:
        o = json.loads(resp)
        return o.get('answer')
    except Exception:
        return None

rows = [json.loads(l) for l in open('gen_1.jsonl')]
wrong = [r for r in rows if r.get('failure') == 'wrong_answer']
print('wrong_answer n =', len(wrong))

# classify: decimal approximation of gold rational?
approx = 0; mismatch = 0; unparsable = 0
examples = []
for r in wrong:
    gold = pract[r['id']]['gold_response']
    try:
        g = json.loads(gold)
    except Exception:
        continue
    ga, ra = g.get('answer'), parse_ans(r['response'])
    if ga is None or ra is None:
        unparsable += 1; continue
    if set(ga) != set(ra):
        mismatch += 1; continue
    ok_all = True
    close_all = True
    for k in ga:
        try:
            gq = sp.Rational(str(ga[k]))
        except Exception:
            gq = None
        try:
            rq = sp.Rational(str(ra[k]))
        except Exception:
            try:
                rq = sp.Rational(str(float(ra[k])))
            except Exception:
                rq = None
        if gq is None or rq is None:
            ok_all = False; close_all = False; break
        if gq != rq:
            ok_all = False
            if abs(float(gq) - float(rq)) > 1e-6 * max(1.0, abs(float(gq))):
                close_all = False
    if ok_all:
        pass  # would be correct
    elif close_all:
        approx += 1
    else:
        mismatch += 1
    if len(examples) < 6 and close_all and not ok_all:
        examples.append((r['id'], ga, ra))
print('decimal-approx-of-gold:', approx, 'mismatch:', mismatch, 'unparsable:', unparsable)
for e in examples:
    print(e)
```