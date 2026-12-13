```python
import os, json
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
with open(W+"/gen_1.jsonl") as f:
    rows = [json.loads(l) for l in f]
print(rows[0].keys())
# find practice jsonl to join gold
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
idmap = {}
with open(prac) as f:
    for l in f:
        r = json.loads(l)
        idmap[r["id"]] = r
print("loaded practice", len(idmap) if 'idmap' in dir() else 0)
```