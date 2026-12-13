```python
# Check sample_ids length and view distribution
import json
ids = json.load(open('sample_ids.json'))
print(type(ids), len(ids))
import collections
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={}
with open(base) as f:
    for line in f:
        r=json.loads(line)
        byid[r['id']]=r
print(sum(1 for i in ids if i in byid))
print(collections.Counter(byid[i]['split'] for i in ids if i in byid))
print(collections.Counter(byid[i]['view'] for i in ids if i in byid))
print(collections.Counter(byid[i]['family'] for i in ids if i in byid))
```