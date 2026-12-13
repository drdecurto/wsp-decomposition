```python
import numpy as np, json
from collections import Counter
ids = json.load(open('sample_ids.json'))
tf = json.load(open('tf_items.json'))
tf_ids = [it['id'] for it in tf]
print(len(ids), len(tf_ids), tf_ids[:5])
gold = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    if r['id'] in set(tf_ids):
        gold[r['id']] = r
print(len(gold))
```