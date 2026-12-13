```python
import json, os
wd = os.getcwd()
rows = [json.loads(l) for l in open(wd + '/gen_1.jsonl')]
from collections import Counter, defaultdict
print(Counter(r['failure'] for r in rows))
print(Counter(r['family'] for r in rows))
# look at a few wrong_facts examples
practice = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    d = json.loads(l)
    practice[d['id']] = d
n = 0
for r in rows:
    if r['failure'] == 'wrong_facts' and n < 6:
        d = practice[r['id']]
        print('='*80)
        print('id', r['id'], r['family'], r['language'], r['view'])
        print('GOLD:', d['gold_response'][:600])
        print('MODEL:', r['response'][:600])
        n += 1
```