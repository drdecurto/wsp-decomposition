```python
# Check gold answer style: exact strings like '6500/17'. Check how often model outputs decimal approximations vs gold fraction.
rows = [json.loads(l) for l in open('gen_1.jsonl')]
ids = {r['id'] for r in rows}
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line)
        if r['id'] in ids: gold[r['id']] = r
        if len(gold) == len(ids): break
import json as J
from collections import Counter
c = Counter()
for r in rows:
    gj = J.loads(gold[r['id']]['gold_response'])
    ga = gj.get('answer', {})
    for k, v in ga.items():
        c['frac' if '/' in str(v) else 'int'] += 1
print(c)
# how often would model's rounded decimal equal gold when rounded to same precision? model outputs like 592.22 vs 5330/9 = 592.2222
close2 = 0
for r in rows:
    if r['failure'] != 'wrong_answer': continue
    gj = J.loads(gold[r['id']]['gold_response'])
    ga = gj.get('answer', {})
    try: ma = J.loads(r['response']).get('answer', {})
    except Exception: continue
    if set(ma) != set(ga): continue
    from fractions import Fraction
    allok = True
    for k in ga:
        try:
            gv = float(Fraction(str(ga[k])))
            mv = float(ma[k])
        except Exception: allok = False; break
        if abs(gv - mv) > 0.01: allok = False; break
    if allok: close2 += 1
print('close within 0.01:', close2)
```