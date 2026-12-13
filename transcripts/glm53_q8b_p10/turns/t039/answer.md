```python
# Trim sample to 512 and save
import json, random

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
with open(WORK + "/set_a.json") as f:
    ids = json.load(f)

random.seed(42)
# Shuffle then take first 512
random.shuffle(ids)
ids = ids[:512]

with open(WORK + "/set_a.json", "w") as f:
    json.dump(ids, f)

print(f"Final sample size: {len(ids)}")
print(f"Sample IDs (first 5): {ids[:5]}")
```