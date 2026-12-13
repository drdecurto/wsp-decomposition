```python
import os, json, random
work = "$WSP_ROOT/runs/ink_v5_q8b_p10/work"
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    practice = [json.loads(line) for line in f]
rows = [r for r in practice if r.get("split") == "practice"]
groups = {}
for r in rows:
    groups.setdefault(r["group_id"], []).append(r["id"])
glist = list(groups.keys())
random.seed(42); random.shuffle(glist)
ids = []
for gid in glist[:20]:
    ids.extend(groups[gid])
ids = ids[:128]
path = os.path.join(work, "practice_ids_128.json")
with open(path, "w") as f:
    json.dump(ids, f)
print("wrote", len(ids), "to", path)
```