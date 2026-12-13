```python
import json, os
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
# check gen_1 summary
p = os.path.join(work, "gen_1.jsonl")
print(os.path.getsize(p))
with open(p) as f:
    lines = f.readlines()
print(len(lines))
# print first record keys
rec = json.loads(lines[0])
print(list(rec.keys()))
```