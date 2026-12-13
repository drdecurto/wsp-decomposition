I need to be careful and disciplined. Let me explore the practice data properly first, then plan my forward passes carefully.```python
# Hypothesis: practice rows are stratified by family/view/language; I need a baseline sample.
# Plan: understand the (family, view, language) structure, then sample ~512 ids for a baseline generate run.
import json, random
from collections import Counter, defaultdict

PATH = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(PATH) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        rows.append(json.loads(line))

# family x view matrix
fv = defaultdict(int)
for r in rows:
    fv[(r["family"], r["view"])] += 1
fams = sorted(set(r["family"] for r in rows))
views = sorted(set(r["view"] for r in rows))
print("family x view counts:")
for f_ in fams:
    print(" ", f_, {v: fv[(f_, v)] for v in views})
print()

# How many distinct languages within each (family, view)?
langs_by_fv = defaultdict(set)
for r in rows:
    langs_by_fv[(r["family"], r["view"])].add(r["language"])
print("num languages per (family,view):")
for f_ in fams:
    print(" ", f_, {v: len(langs_by_fv[(f_, v)]) for v in views})
print()

# Distribution of languages overall
print("languages:", Counter(r["language"] for r in rows))
print()

# Check the id field and semantic_id
ex = rows[0]
print("example id:", ex["id"])
print("example semantic_id:", ex.get("semantic_id"))
print("keys:", list(ex.keys()))
print()

# Look at gold responses - are they all JSON strings?
print("gold_response sample:", ex["gold_response"][:200])
print()

# Views: check what views exist and their meaning
print("views:", Counter(r["view"] for r in rows))
```