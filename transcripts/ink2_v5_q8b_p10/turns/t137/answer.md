```python
import json
from collections import Counter
rows = [json.loads(l) for l in open('gen_1.jsonl')]
gold = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    gold[r['id']] = r
print(len(gold))
shown = 0
for r in rows:
    if r['failure'] == 'wrong_facts' and shown < 6:
        g = gold[r['id']]
        print('='*80)
        print(r['id'], r['family'], r['view'], r['language'])
        print('MODEL:', r['response'][:400])
        print('GOLD :', g['gold_response'][:400])
        shown += 1
```