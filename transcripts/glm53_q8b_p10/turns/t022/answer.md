I need to use real practice IDs. Let me construct a proper stratified sample.```python
# Build a stratified sample of real practice ids and print them for the forward pass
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
print("total rows:", len(rows), "unique ids:", len(by_id))

# stratified sample: for each (family, view, language) pick 1 row
random.seed(42)
sample = []
cells = defaultdict(list)
for r in rows:
    cells[(r["family"], r["view"], r["language"])].append(r)
print("num cells:", len(cells))
for k in sorted(cells.keys()):
    lst = cells[k]
    if lst:
        sample.append(random.choice(lst).get("id"))
print("sample size:", len(sample))
print(sample[:5])
```