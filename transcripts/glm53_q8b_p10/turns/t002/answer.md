```python
# Explore the practice data and understand the task structure
import json, os
from collections import Counter, defaultdict

PRACTICE = "$WSP_ROOT/wsp/practice/practice.jsonl"
WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

rows = []
with open(PRACTICE) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        rows.append(json.loads(line))

print("Total practice rows:", len(rows))
print("Keys:", list(rows[0].keys()))
print()

# Family distribution
fam = Counter(r["family"] for r in rows)
print("Families:", dict(fam))
print()

lang = Counter(r["language"] for r in rows)
print("Languages:", dict(sorted(lang.items())))
print()

view = Counter(r["view"] for r in rows)
print("Views:", dict(view))
print()

# group_id structure
groups = defaultdict(list)
for r in rows:
    groups[r["group_id"]].append((r["language"], r["view"], r["family"]))
gids = sorted(groups.keys())
print("Num group_ids:", len(gids))
print("Sizes of groups:", Counter(len(v) for v in groups.values()))
print()

# Look at one example fully
ex = rows[0]
print("=== EXAMPLE ===")
print(json.dumps(ex, indent=1, ensure_ascii=False)[:4000])
```