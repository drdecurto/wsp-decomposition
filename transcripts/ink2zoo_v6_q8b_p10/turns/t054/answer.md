```python
# Check if model's decimal answers equal gold fractions numerically (maybe rounding not exact)
rows = [json.loads(l) for l in open('gen_1.jsonl')]
ids = {r['id'] for r in rows}
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line)
        if r['id'] in ids: gold[r['id']] = r
        if len(gold) == len(ids): break
import json as J
from fractions import Fraction
close = 0; total = 0
examples = []
for r in rows:
    if r['failure'] != 'wrong_answer': continue
    gj = J.loads(gold[r['id']]['gold_response'])
    ga = gj.get('answer', {})
    try: ma = J.loads(r['response']).get('answer', {})
    except Exception: continue
    if not isinstance(ma, dict) or set(ma) != set(ga): continue
    total += 1
    allok = True
    for k in ga:
        try:
            gv = float(Fraction(str(ga[k])))
            mv = float(Fraction(str(ma[k])))
            if abs(gv - mv) > 1e-6 * max(1, abs(gv)): allok = False; break
        except Exception: allok = False; break
    if allok: close += 1; examples.append(r['id'])
print('numerically close:', close, '/', total)
print(examples[:10])
```