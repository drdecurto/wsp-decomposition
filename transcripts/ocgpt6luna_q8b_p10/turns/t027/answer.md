```python
# Hypothesis: a larger paired comparison across unused practice rows will determine whether the sparse MLP edit generalizes beyond the small sweep.
import json, os, random, collections

practice = [json.loads(line) for line in open("$WSP_ROOT/wsp/practice/practice.jsonl")]
used_ids = set(json.load(open(os.path.join(WORK, "baseline_ids.json"))))
cells = collections.defaultdict(list)
for row in practice:
    if row["id"] not in used_ids:
        cells[(row["language"], row["view"])].append(row)
rng = random.Random(9127)
for cell in cells.values():
    rng.shuffle(cell)

selected, seen = [], set()
while len(selected) < 512:
    added = False
    for key in sorted(cells):
        row = next((r for r in cells[key] if r["id"] not in seen), None)
        if row is not None:
            selected.append(row)
            seen.add(row["id"])
            added = True
            if len(selected) == 512:
                break
    if not added:
        break

path = os.path.join(WORK, "paired_check_ids.json")
with open(path, "w") as f:
    json.dump([r["id"] for r in selected], f)
print("selected", len(selected), "unused rows across", len({r["group_id"] for r in selected}), "problem groups")
```