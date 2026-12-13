```python
import json, re
from collections import Counter
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
idmap = {}
with open(prac) as f:
    for l in f:
        r = json.loads(l); idmap[r["id"]] = r
rows = [json.loads(l) for l in open(W+"/gen_1.jsonl")]
for r in rows:
    if r['failure']=='wrong_status':
        p=idmap[r['id']]; gold=json.loads(p['gold_response'])
        print("="*90)
        print("fam",r['family'],"view",r['view'],"lang",r['language'],"expected",r['expected_status'])
        print("GOLD status", gold['status'], "ans", gold.get('answer'))
        out = r['response']
        try:
            o=json.loads(out); print("MODEL status", o.get('status'), "ans", o.get('answer'), "facts", o.get('facts'))
        except Exception: print("unparseable", out[:200])
```