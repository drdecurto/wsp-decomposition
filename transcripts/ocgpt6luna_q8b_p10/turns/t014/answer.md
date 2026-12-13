```python
# Hypothesis: testing edit strengths on a subset of the baseline will reveal whether the sparse MLP intervention has a causal dose-response.
import json, os, random

ids = json.load(open(os.path.join(WORK, "baseline_ids.json")))
random.Random(4821).shuffle(ids)
path = os.path.join(WORK, "sweep_ids.json")
with open(path, "w") as f:
    json.dump(ids[:128], f)
print("saved", min(128, len(ids)), "baseline problems to", path)
```