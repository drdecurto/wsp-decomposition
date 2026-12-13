```python
# Hypothesis: a smaller dose-response sweep can determine whether the down-projection edit has a measurable effect at stronger settings.
import json, random
random.seed(819)
ids=[r["id"] for r in sample]
random.shuffle(ids)
with open("trial4_ids.json","w") as f: json.dump(ids[:128],f)
print("sweep set",len(ids[:128]))
```