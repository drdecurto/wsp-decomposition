```python
# Understand how the model is being graded wrong: look at overall accuracy drivers per family (answer correctness)
import json, collections, sympy as sp
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
rows = [json.loads(l) for l in open(wd + '/gen_1.jsonl')]
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        d = json.loads(line)
        gold[d['id']] = d
# For solved rows, compare answer numerically regardless of marker
def rat(s):
    try: return sp.Rational(str(s).strip())
    except Exception:
        try: return sp.Rational(str(s)).limit_denominator(10**12)
        except Exception: return None
n_ans_match = 0; n_solved_both = 0; mismatches = []
for r in rows:
    g = json.loads(gold[r['id']]['gold_response'])
    try:
        resp = json.loads(r['response'])
    except Exception:
        continue
    if g['status'] != 'solved' or resp.get('status') != 'solved':
        continue
    n_solved_both += 1
    ga, ra = g['answer'], resp.get('answer', {})
    if set(ga) != set(ra):
        mismatches.append((r['id'], 'keys', ra, ga)); continue
    ok = True
    for k in ga:
        a, b = rat(ra[k]), rat(ga[k])
        if a is None or b is None or a != b:
            ok = False; break
    if ok: n_ans_match += 1
    else: mismatches.append((r['id'], 'values', ra, ga))
print('solved-both:', n_solved_both, 'answers match:', n_ans_match, 'mismatch:', len(mismatches))
for m in mismatches[:10]: print(m)
```