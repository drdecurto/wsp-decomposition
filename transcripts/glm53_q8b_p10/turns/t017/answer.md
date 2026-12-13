```python
# Look at one full group: all rows with the same group_id
import json
from collections import Counter

PATH = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = []
with open(PATH) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        rows.append(json.loads(line))

gid = "186725273545a0b0faf865fd"
group = [r for r in rows if r["group_id"]==gid]
print(f"group {gid}: {len(group)} rows")
print("languages in group:", [r["language"] for r in group])
print("views in group:", sorted(set(r["view"] for r in group)))
print()

for r in group:
    if r["view"]=="base":
        print("PROMPT (base, lang={})".format(r["language"]))
        print(json.dumps(r["prompt"], indent=1, ensure_ascii=False)[:3000])
        print()
        print("GOLD RESPONSE:")
        print(json.dumps(json.loads(r["gold_response"]), indent=1, ensure_ascii=False)[:2000])
        break
```