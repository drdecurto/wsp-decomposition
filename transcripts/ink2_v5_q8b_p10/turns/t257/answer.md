```python
import json
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    prac[r['id']] = r
rows = [json.loads(l) for l in open('gen_1.jsonl')]
wf = [r for r in rows if r['failure']=='wrong_facts']
from collections import Counter
mismatch_keys = Counter()
examples = []
for r in wf:
    p = prac[r['id']]
    g = json.loads(p['gold_response'])['facts']
    try:
        m = json.loads(r['response']).get('facts', {})
    except Exception:
        continue
    for k in set(g) | set(m):
        if g.get(k) != m.get(k):
            mismatch_keys[k] += 1
            if len(examples) < 25:
                examples.append((p['family'], p['view'], k, g.get(k), m.get(k)))
print(mismatch_keys)
for e in examples:
    print(e)
```