```python
import json, os
import numpy as np

# Explore practice data, zoo info, and work folder
base='$WSP_ROOT/wsp/practice_v2'
print(os.listdir(base))
with open(base+'/stats.json') as f:
    stats=json.load(f)
print(json.dumps(stats, indent=1)[:3000])
```