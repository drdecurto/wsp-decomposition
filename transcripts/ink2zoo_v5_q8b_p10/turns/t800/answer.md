```python
# Deep-dive failure breakdown: exact rational format vs reasoning, facts, status
import json, math
from fractions import Fraction
from collections import Counter, defaultdict
W = '$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
P = '$WSP_ROOT/wsp/practice_v2/practice.jsonl'
gold = {}
with open(P) as f:
    for line in f:
        r = json.loads(line)
        gold[r['id']] = r
rows = [json.loads(l) for l in open(W+'/gen_1.jsonl')]
print('rows', len(rows), 'correct', sum(r['correct'] for r in rows))

def fr(s):
    try:
        return Fraction(str(s))
    except Exception:
        try:
            return Fraction(str(float(s))).limit_denominator(10**9)
        except Exception:
            return None

# answer analysis
stats = Counter()
ans_detail = []
for r in rows:
    if r['failure'] != 'wrong_answer':
        continue
    g = json.loads(gold[r['id']]['gold_response'])
    try:
        out = json.loads(r['response'])
    except Exception:
        stats['unparseable'] += 1
        continue
    ga, oa = g.get('answer', {}), out.get('answer', {})
    if not isinstance(oa, dict):
        stats['answer_not_dict'] += 1
        continue
    if set(ga) != set(oa):
        stats['key_mismatch'] += 1
        continue
    exact_all = True; float_all = True
    for k in ga:
        fa, fb = fr(ga[k]), fr(oa[k])
        if fa is None or fb is None:
            exact_all = float_all = False; break
        if fa != fb: exact_all = False
        if abs(float(fa) - float(fb)) > 1e-6 * max(1.0, abs(float(fa))): float_all = False
    if exact_all: stats['exact_equal_but_marked_wrong?'] += 1
    elif float_all: stats['float_equal_format'] += 1
    else: stats['real_reasoning_error'] += 1
print(stats)

# status x view
print('failure x view:')
ct = Counter((r['view'], r['failure']) for r in rows)
for v in sorted(set(r['view'] for r in rows)):
    tot = sum(1 for r in rows if r['view'] == v)
    bad = sum(1 for r in rows if r['view'] == v and not r['correct'])
    print(v, tot, 'bad', bad, dict(Counter(r['failure'] for r in rows if r['view'] == v and not r['correct'])))
```