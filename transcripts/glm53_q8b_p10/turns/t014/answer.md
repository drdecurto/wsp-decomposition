```python
# Check the split field and set up my evaluation sample
import json
from collections import Counter

PATH = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(PATH) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        rows.append(json.loads(line))

print("split values:", Counter(r["split"] for r in rows))
print("source values:", Counter(r["source"] for r in rows))
print("kind values:", Counter(r["kind"] for r in rows))
print()

# Check relationship between group_id and view/language
ex_g = Counter()
for r in rows:
    ex_g[(r["group_id"], r["view"])] += 1
print("group_id x view count sample:", list(ex_g.items())[:5])
print()

# How many unique problems per view?
for v in ["base","boundary","paraphrase","counterfactual"]:
    problems = [r for r in rows if r["view"]==v]
    print(f"view={v}: {len(problems)} rows, {len(set(r['group_id'] for r in problems))} groups")
``````python
# Check the split field and set up my evaluation sample
import json
from collections import Counter

PATH = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(PATH) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        rows.append(json.loads(line))

print("split values:", Counter(r["split"] for r in rows))
print("source values:", Counter(r["source"] for r in rows))
print("kind values:", Counter(r["kind"] for r in rows))
print()

# Check relationship between group_id and view/language
ex_g = Counter()
for r in rows:
    ex_g[(r["group_id"], r["view"])] += 1
print("group_id x view count sample:", list(ex_g.items())[:5])
print()

# How many unique problems per view?
for v in ["base","boundary","paraphrase","counterfactual"]:
    problems = [r for r in rows if r["view"]==v]
    print(f"view={v}: {len(problems)} rows, {len(set(r['group_id'] for r in problems))} groups")
```