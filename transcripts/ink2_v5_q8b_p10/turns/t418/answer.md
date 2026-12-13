```python
# Quantify decimal-approximation failures: model answer close to gold but not exactly equal
import json, sympy as sp, collections
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
rows = [json.loads(l) for l in open(wd + '/gen_1.jsonl')]
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        d = json.loads(line)
        gold[d['id']] = d
def rat(s):
    try: return sp.Rational(str(s).strip())
    except Exception:
        try: return sp.Rational(str(s)).limit_denominator(10**15)
        except Exception: return None
near = 0; far = 0; gold_frac = 0; examples = []
for r in rows:
    if r['failure'] != 'wrong_answer': continue
    g = json.loads(gold[r['id']]['gold_response'])
    try: resp = json.loads(r['response'])
    except Exception: continue
    ga, ra = g['answer'], resp.get('answer', {})
    if set(ga) != set(ra): far += 1; continue
    ok_all_near = True; ok_exact = True
    for k in ga:
        a, b = rat(ra[k]), rat(ga[k])
        if a is None or b is None: ok_all_near = False; ok_exact=False; break
        if a != b:
            ok_exact = False
            if abs(float(a) - float(b)) > 1e-6 * max(1.0, abs(float(b))):
                ok_all_near = False
    if ok_exact: continue  # wouldn't be wrong_answer then
    if ok_all_near: near += 1; examples.append((r['id'], r['family'], ra, ga))
    else: far += 1
    if '/' in str(list(ga.values())): gold_frac += 1
print('wrong answers numerically CLOSE to gold (decimal truncation):', near)
print('wrong answers far from gold:', far)
print('gold answers containing fraction:', gold_frac)
for e in examples[:12]: print(e)
```