```python
# Hypothesis: saving the balanced baseline under the kernel's permitted WORK directory enables the first diagnostic generation.
import json, random, collections, os

practice = "$WSP_ROOT/wsp/practice/practice.jsonl"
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

path = os.path.join(WORK, "baseline_ids.json")
with open(path, "w") as f:
    json.dump([row["id"] for row in chosen], f)
print("saved", path, "problems", len(chosen), "distinct groups", len(used_groups))
```