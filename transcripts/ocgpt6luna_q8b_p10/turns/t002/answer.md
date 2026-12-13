```python
# Hypothesis: a balanced baseline across languages and views will identify the dominant failure modes before any weight edits.
import json, os, random, collections

practice = "$WSP_ROOT/wsp/practice/practice.jsonl"
work = "$WSP_ROOT/runs/ocgpt6luna_q8b_p10/work"
rows = [json.loads(line) for line in open(practice)]
rng = random.Random(193)
cells = collections.defaultdict(list)
for row in rows:
    cells[(row["language"], row["view"])].append(row)
for cell in cells.values():
    rng.shuffle(cell)

chosen, used_groups = [], set()
while len(chosen) < 512:
    added = False
    for key in sorted(cells):
        row = next((r for r in cells[key] if r["group_id"] not in used_groups), None)
        if row is not None:
            chosen.append(row)
            used_groups.add(row["group_id"])
            added = True
            if len(chosen) == 512:
                break
    if not added:
        break

os.makedirs(work, exist_ok=True)
ids_path = os.path.join(work, "baseline_ids.json")
with open(ids_path, "w") as f:
    json.dump([row["id"] for row in chosen], f)
print("selected", len(chosen), "distinct groups", len(used_groups),
      "languages", len({r["language"] for r in chosen}),
      "views", len({r["view"] for r in chosen}))
```