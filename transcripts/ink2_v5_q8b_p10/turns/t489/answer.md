```python
# Deep analysis: compare model answers vs gold answers as rationals
import json, os, re, math
from fractions import Fraction
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
sample_ids = set(json.load(open('sample_ids.json')))
practice = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line)
        if r['id'] in sample_ids:
            practice[r['id']] = r
print('practice loaded', len(practice))

def parse_resp(text):
    # find json object
    m = re.search(r'\{.*\}', text, re.S)
    if not m: return None
    try: return json.loads(m.group(0))
    except Exception: return None

def to_frac(s):
    s = str(s).strip()
    try:
        if '/' in s:
            a, b = s.split('/', 1)
            return Fraction(int(a.strip()), int(b.strip()))
        return Fraction(s)
    except Exception:
        try:
            return Fraction(float(s)).limit_denominator(10**12)
        except Exception:
            return None

rows = [json.loads(l) for l in open('gen_1.jsonl')]
import collections
stats = collections.Counter()
truncate, wrongval, eq = [], [], []
for r in rows:
    if r['correct']: continue
    if r['failure'] != 'wrong_answer': continue
    p = practice[r['id']]
    gold = json.loads(p['gold_response'])
    mdl = parse_resp(r['response'])
    if mdl is None:
        stats['unparseable'] += 1; continue
    ga, ma = gold.get('answer', {}), mdl.get('answer', {})
    if set(ga) != set(ma):
        stats['key_mismatch'] += 1; continue
    all_eq = True; any_trunc = False; any_wrong = False
    for k in ga:
        gf, mf = to_frac(ga[k]), to_frac(ma[k])
        if gf is None or mf is None:
            stats['unparseable_num'] += 1; all_eq=None; break
        if gf == mf: continue
        all_eq = False
        # truncation?
        if abs(float(gf) - float(mf)) < max(1e-6, abs(float(gf))*1e-6) or (str(ma[k]).count('.')==1 and len(str(ma[k]).split('.')[1])<=3):
            any_trunc = True
        else:
            any_wrong = True
    if all_eq is None: continue
    if all_eq: stats['all_equal_but_marked_wrong'] += 1
    elif any_trunc and not any_wrong: stats['truncated_decimal'] += 1; truncate.append(r['id'])
    elif any_wrong: stats['wrong_value'] += 1; wrongval.append(r['id'])
    else: stats['other'] += 1
print(stats)
json.dump({'truncate': truncate, 'wrongval': wrongval}, open('answer_analysis.json','w'))
```