```python
# Investigate wrong_facts rows where all facts match exactly by my comparison
import json, os, re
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
rows = [json.loads(l) for l in open('gen_1.jsonl')]
shown = 0
for r in rows:
    if r['failure'] != 'wrong_facts': continue
    gold = json.loads(practice[r['id']]['gold_response'])
    mdl = parse_resp(r['response'])
    if mdl is None: continue
    gf, mf = gold.get('facts', {}), mdl.get('facts', {})
    if set(gf) != set(mf): continue
    # quick check all equal ignoring type
    def eq(a,b):
        try:
            fa = Fraction(a) if not isinstance(a,(int,float)) else Fraction(a).limit_denominator(10**15)
            fb = Fraction(b) if not isinstance(b,(int,float)) else Fraction(b).limit_denominator(10**15)
            return fa == fb
        except Exception:
            return str(a).strip() == str(b).strip()
    if all(eq(gf[k], mf[k]) for k in gf):
        shown += 1
        if shown <= 5:
            print('---', r['id'], r['family'], r['view'], r['language'])
            print('gold facts:', gf)
            print('model facts:', mf)
            print('model full:', r['response'][:400])
print('total such rows:', shown)
```