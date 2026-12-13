```python
# Reconstruct the lay of the land: practice stats, failure modes
import json, collections
stats = json.load(open('$WSP_ROOT/wsp/practice_v2/stats.json'))
print(json.dumps(stats, indent=1)[:3000])
```