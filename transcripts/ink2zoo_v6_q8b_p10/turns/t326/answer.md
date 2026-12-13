```python
# Select 512 fresh practice ids (excluding ones already used in gen_1/gen_2/sweep/samples) for a paired test
import json, random
used = set()
for f in ["sample_ids.json","sweep_ids.json","sample_A.json","sample_C.json"]:
    try:
        used.update(json.load(open(f)))
    except Exception as e:
        print("skip", f, e)
ids = []
practice_path = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
groups = set()
with open(practice_path) as fh:
    for line in fh:
        d = json.loads(line)
        if d.get("split") != "practice":
            continue
        if d["id"] in used:
            continue
        ids.append(d["id"])
        if len(ids) >= 600:
            break
print("fresh ids collected", len(ids))
json.dump(ids[:512], open("fresh_ids.json","w"))
```