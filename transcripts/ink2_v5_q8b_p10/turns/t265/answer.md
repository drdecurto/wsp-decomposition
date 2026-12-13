```python
import json, numpy as np
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l); prac[r['id']] = r
items = json.load(open('tf_items.json'))
print(items[0])
p = prac[items[0]['id']]
print(p['id'], p['gold_response'])
```