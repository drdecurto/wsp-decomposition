```python
# Check the distribution of the first 600 fresh ids across language/view; if skewed, resample stratified
import json, collections
dist = collections.Counter()
fam = collections.Counter()
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as fh:
    for line in fh:
        d = json.loads(line)
        if d.get("split") != "practice": continue
        dist[(d["language"], d["view"])] += 1
        fam[d["family"]] += 1
print("total pairs", len(dist), "families", fam)
print(sorted(dist.items())[:20])
```