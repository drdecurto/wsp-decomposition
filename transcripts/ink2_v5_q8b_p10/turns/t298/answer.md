```python
import json
from collections import Counter
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
idmap = {}
with open(prac) as f:
    for l in f:
        r = json.loads(l); idmap[r["id"]] = r
rows = [json.loads(l) for l in open(W+"/gen_1.jsonl")]
for r in rows:
    if r['family']=='variance' and r['language']=='eu':
        p=idmap[r['id']]
        print("VIEW", r['view'], "id", r['id'])
        print(p['prompt'][1]['content'])
        print("GOLD", p['gold_response'])
        print("MODEL", r['response'][:300])
        print("="*100)
        break
```