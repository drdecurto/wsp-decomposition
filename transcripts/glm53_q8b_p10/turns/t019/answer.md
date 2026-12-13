```python
# Look at examples across views/languages to understand the task, then build a stratified baseline sample.
import json, random
from collections import Counter, defaultdict

PATH = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(PATH) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        rows.append(json.loads(line))

# Print a few examples: one base + one units (feet/s), one paraphrase, to understand formatting
def show(idx):
    r = rows[idx]
    print("="*90)
    print("family:", r["family"], "| view:", r["view"], "| lang:", r["language"], "| id:", r["id"])
    print("PROMPT:")
    print(json.dumps(r["prompt"], indent=1, ensure_ascii=False)[:2500])
    print()
    print("GOLD RESPONSE:")
    print(json.dumps(json.loads(r["gold_response"]), indent=1, ensure_ascii=False)[:2500])

show(0)
# Find an example with units
units_idx = None
for i, r in enumerate(rows):
    if r["view"] == "units":
        units_idx = i
        break
if units_idx is not None:
    show(units_idx)
```