```python
import json, random, collections
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
gen1_ids = set(json.loads(l)["id"] for l in open(work+"/gen_1.jsonl"))
rows = []
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    for line in f:
        r = json.loads(line)
        if r["split"] != "practice": continue
        rows.append((r["id"], r["group_id"], r["family"], r["view"], r["language"]))
print(len(rows))
fresh = [r for r in rows if r[0] not in gen1_ids]
print(len(fresh))
# split fresh into A (384) and C (384), stratified-ish by family
random.seed(123)
random.shuffle(fresh)
A = fresh[:384]
C = fresh[384:768]
json.dump([r[0] for r in A], open(work+"/sample_A.json","w"))
json.dump([r[0] for r in C], open(work+"/sample_C.json","w"))
print(collections.Counter(r[2] for r in A))
print(collections.Counter(r[3] for r in A))
```