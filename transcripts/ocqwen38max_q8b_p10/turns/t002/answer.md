```python
# Hypothesis: a stratified diagnostic sample and a held-out split by group_id will let us diagnose failures and later confirm edits without overfitting.
import json, os, collections, random

practice = "$WSP_ROOT/wsp/practice"
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
os.makedirs(work, exist_ok=True)

rows = []
with open(os.path.join(practice, "practice.jsonl")) as f:
    for line in f:
        r = json.loads(line)
        # Test views are the eight listed; practice includes extra "units" which we can mostly ignore for diagnosis.
        if r["view"] in {"base","paraphrase","distractor","context_academic","context_business","expansion","boundary","counterfactual"}:
            rows.append(r)

print("rows in 8 test views:", len(rows))
by_group = collections.defaultdict(list)
by_family = collections.defaultdict(list)
for r in rows:
    by_group[r["group_id"]].append(r)
    by_family[r["family"]].append(r)

print("groups:", len(by_group))
print("families:", {k: len(v) for k,v in by_family.items()})
# See group sizes
sizes = collections.Counter(len(v) for v in by_group.values())
print("group sizes:", sizes)

# Show a few group ids by family
for fam, rs in by_family.items():
    gs = sorted({r["group_id"] for r in rs})
    print(fam, "groups:", len(gs), "first:", gs[:3])
```