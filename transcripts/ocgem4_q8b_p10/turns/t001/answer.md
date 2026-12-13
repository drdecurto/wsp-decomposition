```python
# Hypothesis: Inspect practice data statistics, problem structure, and tensor names to design a balanced 512-problem diagnostic set and a held-out validation set.
import json, os, random
from collections import Counter, defaultdict

practice_dir = "$WSP_ROOT/wsp/practice"
work_dir = "runs/ocgem4_q8b_p10/work"
os.makedirs(work_dir, exist_ok=True)

with open(os.path.join(practice_dir, "stats.json")) as f:
    stats = json.load(f)
print("STATS:", json.dumps(stats, indent=2)[:2000])

problems = []
with open(os.path.join(practice_dir, "practice.jsonl")) as f:
    for line in f:
        problems.append(json.loads(line))

print(f"Total problems: {len(problems)}")
print("Sample keys:", list(problems[0].keys()))
print("Sample problem[0] family, lang, view, group_id:", problems[0]["family"], problems[0]["language"], problems[0]["view"], problems[0]["group_id"])
print("Sample prompt:", json.dumps(problems[0]["prompt"], ensure_ascii=False)[:600])
print("Sample gold_response:", json.dumps(problems[0]["gold_response"], ensure_ascii=False)[:600])

# Check group_ids, families, views, languages, statuses
groups = defaultdict(list)
for p in problems:
    groups[p["group_id"]].append(p)
print(f"Total distinct group_ids: {len(groups)}")
statuses = Counter(json.loads(p["gold_response"])["status"] if isinstance(p["gold_response"], str) else p["gold_response"]["status"] for p in problems)
print("Gold statuses:", statuses)
views = Counter(p["view"] for p in problems)
print("Views:", views)
families = Counter(p["family"] for p in problems)
print("Families:", families)
langs = Counter(p["language"] for p in problems)
print("Languages:", langs)
print("CONFIG:", CONFIG)
print("First 15 NAMES:", NAMES[:15])
```