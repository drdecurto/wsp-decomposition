```python
# Build a stratified diagnostic sample (~500 problems) and save IDs to a JSON file
import json, collections, random

practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(practice_path) as f:
    for line in f:
        rows.append(json.loads(line))

random.seed(42)
by_cell = collections.defaultdict(list)
for r in rows:
    by_cell[(r["family"], r["view"], r["language"])].append(r)

# Take 1 problem per (family, view, language) cell
sample = []
for fam in sorted(set(r["family"] for r in rows)):
    for v in sorted(set(r["view"] for r in rows)):
        for l in sorted(set(r["language"] for r in rows)):
            key = (fam, v, l)
            if key in by_cell:
                sample.append(random.choice(by_cell[key]))

random.shuffle(sample)
ids = [r["id"] for r in sample]

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
with open(WORK + "/set_a.json", "w") as f:
    json.dump(ids, f)

print(f"Sample size: {len(sample)}")
print(f"Views: {dict(collections.Counter(r['view'] for r in sample))}")
print(f"Languages: {dict(collections.Counter(r['language'] for r in sample))}")
print(f"Families: {dict(collections.Counter(r['family'] for r in sample))}")
print(f"Saved IDs to {WORK}/set_a.json")
```