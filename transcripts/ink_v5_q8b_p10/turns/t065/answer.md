```python
import os, json, random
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
with open("practice_ids_128.json", "w") as f:
    json.dump(ids, f)
print("wrote", len(ids), "ids to practice_ids_128.json")
print("cwd:", os.getcwd())
```