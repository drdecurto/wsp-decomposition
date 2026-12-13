```python
import os, json
work = "$WSP_ROOT/runs/ink_v5_q8b_p10/work"
os.makedirs(work, exist_ok=True)
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    rows = [json.loads(line) for line in f if not f.tell()]
# Actually just load first 5 to check
# Better: load ids from earlier if saved? Not saved because previous python didn't execute due to formatting.
# We will create file directly now by reading practice.
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    practice = [json.loads(line) for line in f]
practice_rows = [r for r in practice if r.get("split")=="practice"]
import random
random.seed(42)
groups = {}
for r in practice_rows:
    groups.setdefault(r["group_id"], []).append(r["id"])
groups_list = list(groups.keys())
random.shuffle(groups_list)
ids = []
for gid in groups_list[:20]:
    ids.extend(groups[gid])
ids = ids[:128]
with open(os.path.join(work, "practice_ids_128.json"), "w") as f:
    json.dump(ids, f)
print("written", len(ids), "to", work)
```

Wait I used f.tell() incorrectly but second read is fine. Need exactly one block, starts with ```python and nothing else. Let me fix correctly.```python
import os, json, random
work = "$WSP_ROOT/runs/ink_v5_q8b_p10/work"
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    practice = [json.loads(line) for line in f]
practice_rows = [r for r in practice if r.get("split") == "practice"]
groups = {}
for r in practice_rows:
    groups.setdefault(r["group_id"], []).append(r["id"])
groups_list = list(groups.keys())
random.seed(42)
random.shuffle(groups_list)
ids = []
for gid in groups_list[:20]:
    ids.extend(groups[gid])
ids = ids[:128]
with open(os.path.join(work, "practice_ids_128.json"), "w") as f:
    json.dump(ids, f)
print("wrote", len(ids), "ids to", os.path.join(work, "practice_ids_128.json"))
```