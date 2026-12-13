```python
import json
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
idmap = {}
with open(prac) as f:
    for l in f:
        r = json.loads(l); idmap[r["id"]] = r
rows = [json.loads(l) for l in open(W+"/gen_1.jsonl")]
n=0
for r in rows:
    if r['failure'] is None:
        print(r['response'][:400])
        print("="*90)
        n+=1
        if n>=3: break
```