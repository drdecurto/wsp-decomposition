```python
import json
with open("$WSP_ROOT/wsp/practice_v2/stats.json") as f: s=json.load(f)
print(s.keys(), s.get("split_counts"))
```