```python
import json, numpy as np, torch, os
zoo = "$WSP_ROOT/wsp/zoo8b"
ADAPTERS = list(json.load(open(zoo+"/zoo.json")).keys())
print(ADAPTERS)
```