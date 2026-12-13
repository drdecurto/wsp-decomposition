```python
import json
from collections import Counter
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    prac[r['id']] = r
rows = [json.loads(l) for l in open('gen_1.jsonl')]
units = [r for r in rows if prac[r['id']]['view']=='units']
print('units n=', len(units))
for r in units[:4]:
    p = prac[r['id']]
    print('='*70)
    print(p['prompt'][-1]['content'][:400])
    print('GOLD:', p['gold_response'])
    print('MODEL:', r['response'][:400])
```