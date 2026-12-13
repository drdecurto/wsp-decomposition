```python
# Hypothesis: a strength sweep on disjoint problem groups will test whether the sparse layer-35 edit causally improves exact-answer behavior.
import json, os, random, collections

practice = [json.loads(line) for line in open("$WSP_ROOT/wsp/practice/practice.jsonl")]
baseline = set(json.load(open(os.path.join(WORK, "baseline_ids.json"))))
used_groups = {r["group_id"] for r in practice if r["id"] in baseline}
cells = collections.defaultdict(list)
for r in practice:
    if r["group_id"] not in used_groups:
        cells[(r["language"], r["view"])].append(r)
rng = random.Random(4821)
for cell in cells.values():
    rng.shuffle(cell)

selected, groups = [], set()
while len(selected) < 128:
    added = False
    for key in sorted(cells):
        row = next((r for r in cells[key] if r["group_id"] not in groups), None)
        if row is not None:
            selected.append(row)
            groups.add(row["group_id"])
            added = True
            if len(selected) == 128:
                break
    if not added:
        break

path = os.path.join(WORK, "sweep_ids.json")
with open(path, "w") as f:
    json.dump([r["id"] for r in selected], f)
print("saved", len(selected), "disjoint problems to", path)
```