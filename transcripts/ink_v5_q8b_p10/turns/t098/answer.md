```python
import os, json, random
path = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
ids = []
with open(path) as f:
    for line in f:
        d = json.loads(line)
        if d.get("split") == "practice":
            ids.append(d["id"])
random.seed(7)
sample = random.sample(ids, 64)
with open("./final_64.json","w") as f:
    json.dump(sample, f)
print("written", len(sample))
```