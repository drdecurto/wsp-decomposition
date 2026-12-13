```python
# Build a stratified 320-problem sample, save to work folder, print ids as JSON array
import json, random
from collections import Counter, defaultdict

PATH = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(PATH) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        rows.append(json.loads(line))

by_id = {r["id"]: r for r in rows}
random.seed(1234)

views = ['base', 'paraphrase', 'distractor', 'boundary', 'context_academic', 'context_business', 'expansion', 'counterfactual']
langs = sorted(set(r["language"] for r in rows))
fams = sorted(set(r["family"] for r in rows))

# For each (view, language) cell, pick ~3 problems from rotating families
cells = defaultdict(list)
for r in rows:
    cells[(r["view"], r["language"])].append(r)

sample = []
for v in views:
    for l in langs:
        lst = cells[(v, l)]
        by_fam = defaultdict(list)
        for r in lst:
            by_fam[r["family"]].append(r)
        # rotate families to cover different families across cells
        for i, f_target in enumerate(fams):
            pool = by_fam.get(f_target, [])
            if pool and (i < 3):
                sample.append(random.choice(pool)["id"])

sample = sample[:320]
print("sample size:", len(sample))
print(json.dumps(sample))
```