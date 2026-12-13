```python
import os, json
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
with open(W+"/gen_1.jsonl") as f:
    rows = [json.loads(l) for l in f]
from collections import Counter
print(Counter(r['failure'] for r in rows))
print(Counter(r['family'] for r in rows))
# join with practice
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
idmap = {}
with open(prac) as f:
    for l in f:
        r = json.loads(l)
        idmap[r["id"]] = r
# print wrong facts examples
n=0
for r in rows:
    if r['failure']=='wrong_facts':
        n+=1
        if n>3: break
        p = idmap[r['id']]
        print("="*80)
        print("FAMILY", r['family'], "VIEW", r['view'], "LANG", r['language'])
        print("GOLD facts:", json.loads(p['gold_response']).get('facts'))
        print("MODEL:", r['response'][:400])
```