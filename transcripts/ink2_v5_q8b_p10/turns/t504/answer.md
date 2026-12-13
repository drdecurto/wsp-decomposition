```python
# Re-classify wrong_answer precisely: exact rational equality vs numeric closeness
import json, os, re, collections
from fractions import Fraction
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
sample_ids = set(json.load(open('sample_ids.json')))
practice = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line)
        if r['id'] in sample_ids: practice[r['id']] = r
def parse_resp(text):
    m = re.search(r'\{.*\}', text, re.S)
    if not m: return None
    try: return json.loads(m.group(0))
    except Exception: return None
def F(s):
    if isinstance(s, bool): return None
    if isinstance(s, (int, float)):
        try: return Fraction(s).limit_denominator(10**15)
        except Exception: return None
    s = str(s).strip()
    try: return Fraction(s)  # handles a/b and decimals exactly
    except Exception: return None
rows = [json.loads(l) for l in open('gen_1.jsonl')]
cls = collections.Counter(); eq_num = []
for r in rows:
    if r['failure'] != 'wrong_answer': continue
    p = practice[r['id']]; gold = json.loads(p['gold_response']); mdl = parse_resp(r['response'])
    if mdl is None: cls['unparseable'] += 1; continue
    ga, ma = gold.get('answer', {}), mdl.get('answer', {})
    if set(ga) != set(ma): cls['key_mismatch'] += 1; continue
    rowstat = []
    for k in ga:
        gf, mf = F(ga[k]), F(ma[k])
        if gf is None or mf is None:
            rowstat.append('unparse'); continue
        if gf == mf: rowstat.append('exact_eq')   # would grader catch this? shouldn't happen
        elif abs(float(gf)-float(mf)) < 1e-9*max(1.0,abs(float(gf))): rowstat.append('num_eq_format')
        else: rowstat.append('wrong')
    cls['+'.join(sorted(set(rowstat)))] += 1
    if 'wrong' not in rowstat and 'unparse' not in rowstat: eq_num.append(r['id'])
print(cls)
print('numerically-equal-but-wrong-format count:', len(eq_num))
```