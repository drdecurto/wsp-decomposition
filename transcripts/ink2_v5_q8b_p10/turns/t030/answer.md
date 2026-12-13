```python
# Write sample ids to the actual writable work folder
import json, random, os
base = "$WSP_ROOT"
work = os.getcwd()
with open(base + "/wsp/practice_v2/practice.jsonl") as f:
    rows = [json.loads(l) for l in f]
prac = [r for r in rows if r["split"] == "practice"]
random.seed(0)
cells = {}
for r in prac:
    cells.setdefault((r["view"], r["language"]), []).append(r)
sample = []
for k, v in cells.items():
    random.shuffle(v)
    sample += v[:3]
print(len(sample))
with open(work + "/sample_ids.json", "w") as f:
    json.dump([r["id"] for r in sample], f)
```