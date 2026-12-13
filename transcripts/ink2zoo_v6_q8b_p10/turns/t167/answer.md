```python
import json
from collections import Counter
# Load gold for the 100 problems in gen_2, analyze failure answer formats
ids = [json.loads(l)['id'] for l in open('gen_2_original.jsonl')]
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        d = json.loads(line)
        if d['id'] in set(ids):
            gold[d['id']] = d
print(len(gold))
print(list(gold[ids[0]].keys()))
```