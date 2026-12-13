```python
# Build a stratified baseline sample: ~512 ids spread over families x views x languages.
import json, random
from collections import Counter, defaultdict

PATH = "$WSP_ROOT/wsp/practice/practice.jsonl"
by_id = {}
rows = []
with open(PATH) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        r = json.loads(line)
        rows.append(r)
        by_id[r["id"]] = r

random.seed(0)
fams = sorted(set(r["family"] for r in rows))
views = sorted(set(r["view"] for r in rows))
langs = sorted(set(r["language"] for r in rows))
print("fams:", fams)
print("views:", views)
print("langs:", langs)
print("rows:", len(rows))

# Show the prompt for one non-English example to see the multilingual structure
ex = [r for r in rows if r["language"] != "en"][0]
print(json.dumps(ex["prompt"], indent=1, ensure_ascii=False)[:2000])
```