```python
import os, json
from collections import Counter
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
idmap = {}
with open(prac) as f:
    for l in f:
        r = json.loads(l); idmap[r["id"]] = r
with open(W+"/gen_1.jsonl") as f:
    rows = [json.loads(l) for l in f]
# by family and failure
for fam in ['energy','mean','product','variance','affine','rate']:
    sub = [r for r in rows if r['family']==fam]
    c = Counter(r['failure'] for r in sub)
    print(fam, c)
print()
# expected status distribution
print(Counter(r['expected_status'] for r in rows))
```