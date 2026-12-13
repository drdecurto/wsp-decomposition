```python
# Explore environment: files, practice data stats, notes
import os, json
base = "$WSP_ROOT"
print(os.listdir(base + "/wsp/practice_v2"))
with open(base + "/wsp/practice_v2/stats.json") as f:
    stats = json.load(f)
print(json.dumps(stats, indent=1)[:3000])
```