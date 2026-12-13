```python
# Select a stratified sample of practice problems for baseline generation
import json, random, os
base = "$WSP_ROOT"
work = base + "/runs/ink2_v5_q8b_p10/work"
os.makedirs(work, exist_ok=True)
with open(base + "/wsp/practice_v2/practice.jsonl") as f:
    rows = [json.loads(l) for l in f]
prac = [r for r in rows if r["split"] == "practice"]
random.seed(0)
# stratified by view and language
from collections import Counter
print(Counter(r["view"] for r in prac))
print(Counter(r["language"] for r in prac))
# sample 384 problems, stratified
sample = []
views = list(set(r["view"] for r in prac))
langs = list(set(r["language"] for r in prac))
per_cell = max(1, 384 // (len(views)*len(langs)))
cells = {}
for r in prac:
    cells.setdefault((r["view"], r["language"]), []).append(r)
for k, v in cells.items():
    random.shuffle(v)
    sample += v[:per_cell]
print(len(sample))
with open(work + "/sample_ids.json", "w") as f:
    json.dump([r["id"] for r in sample], f)
```