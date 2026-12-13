```python
import json, re
from collections import Counter
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
idmap = {}
with open(prac) as f:
    for l in f:
        r = json.loads(l); idmap[r["id"]] = r
rows = [json.loads(l) for l in open(W+"/gen_1.jsonl")]
# categorize wrong_answer by comparing model answer vs gold answer strings
import math
cat = Counter()
ex = {}
for r in rows:
    if r['failure'] != 'wrong_answer': continue
    gold = json.loads(idmap[r['id']]['gold_response'])
    try:
        out = json.loads(r['response'])
    except Exception:
        m = re.search(r'\{.*\}', r['response'], re.S)
        out = json.loads(m.group(0)) if m else None
    if out is None: cat['unparseable']+=1; continue
    oa = out.get('answer'); ga = gold.get('answer')
    if not isinstance(oa, dict): cat['not_dict']+=1; continue
    if set(oa) != set(ga): cat['keys']+=1; ex.setdefault('keys',(ga,oa)); continue
    from fractions import Fraction
    ok=True
    for k in oa:
        try:
            fa=Fraction(str(oa[k])); fg=Fraction(str(ga[k]))
            if fa!=fg: ok=False
        except Exception: ok=False
    if ok: cat['rational_equal']+=1
    else:
        cat['truly_wrong']+=1
print(cat)
if 'keys' in ex: print("keys example", ex['keys'])
```