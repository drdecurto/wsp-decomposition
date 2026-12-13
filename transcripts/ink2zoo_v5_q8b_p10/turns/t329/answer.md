```python
import json, collections, os
rows = [json.loads(l) for l in open("gen_1.jsonl")]
byfail = collections.defaultdict(list)
for r in rows: byfail[r["failure"]].append(r)
# look at failure by view
for f, rs in byfail.items():
    print(f, collections.Counter(r["view"] for r in rs))
```