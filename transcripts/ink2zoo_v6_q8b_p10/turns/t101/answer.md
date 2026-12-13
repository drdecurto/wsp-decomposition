```python
import json, collections
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
fail = collections.Counter(); lang = collections.Counter(); view = collections.Counter()
corr_by = collections.Counter(); tot_by = collections.Counter()
rows = []
with open(work + "/gen_1.jsonl") as f:
    for line in f:
        d = json.loads(line); rows.append(d)
        tot_by[d["language"]] += 1
        if d["correct"]: corr_by[d["language"]] += 1
        else: fail[d["failure"]] += 1
print("failures:", fail)
for L in sorted(tot_by): print(L, corr_by[L], "/", tot_by[L])
```