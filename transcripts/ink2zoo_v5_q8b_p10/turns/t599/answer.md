```python
import json
p='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
rows=[]
with open(p) as f:
    for l in f:
        r=json.loads(l)
        if r.get('split')=='practice':
            rows.append(r)
        if len(rows)>4000: break
print(len(rows))
import collections
print(collections.Counter(r['family'] for r in rows))
print(collections.Counter(r['view'] for r in rows))
```