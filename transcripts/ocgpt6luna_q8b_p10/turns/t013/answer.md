```python
# Hypothesis: the baseline covered nearly all practice groups, so inspect the remaining group count and select every genuinely held-out group for the edit sweep.
import json, os, collections

practice = [json.loads(line) for line in open("$WSP_ROOT/wsp/practice/practice.jsonl")]
baseline_ids = set(json.load(open(os.path.join(WORK, "baseline_ids.json"))))
baseline_groups = {r["group_id"] for r in practice if r["id"] in baseline_ids}
all_groups = {r["group_id"] for r in practice}
remaining = [r for r in practice if r["group_id"] not in baseline_groups]
print("rows", len(practice), "groups", len(all_groups), "baseline groups", len(baseline_groups),
      "remaining groups", len(all_groups - baseline_groups), "remaining rows", len(remaining))
print("rows/group examples:", collections.Counter(r["group_id"] for r in practice).most_common(3))
# Use one row per remaining group, spread across language/view where possible.
chosen, seen = [], set()
for r in remaining:
    if r["group_id"] not in seen:
        chosen.append(r)
        seen.add(r["group_id"])
path = os.path.join(WORK, "sweep_ids.json")
with open(path, "w") as f:
    json.dump([r["id"] for r in chosen[:128]], f)
print("saved sweep sample", min(128, len(chosen)), "to", path)
```