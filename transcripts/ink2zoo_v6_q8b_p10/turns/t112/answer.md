```python
import json, random
W = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
gen_ids = {json.loads(l)["id"] for l in open("$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work/gen_1.jsonl")}
# stratified sample by family x view x language target 128
rows = []
with open(W) as f:
    for line in f:
        r = json.loads(line)
        if r["split"] == "practice" and r["id"] not in gen_ids:
            rows.append(r)
random.seed(0)
# keep group diversity: sample evenly across families/views
random.shuffle(rows)
rows.sort(key=lambda r: (r["family"], r["view"]))
# simple proportional sample
import collections
by = collections.defaultdict(list)
for r in rows: by[(r["family"], r["view"])].append(r)
keys = list(by)
out = []
per = max(1, 128 // len(keys))
for k in keys:
    out.extend(by[k][:per])
random.shuffle(out)
out = out[:128]
print(len(out), collections.Counter(r["family"] for r in out))
json.dump([r["id"] for r in out], open("$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work/sweep_ids.json","w"))
```