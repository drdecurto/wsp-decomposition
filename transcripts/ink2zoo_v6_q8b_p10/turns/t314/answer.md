```python
# Check zoo info descriptions and consensus stats structure
import numpy as np, json
for a in ADAPTERS:
    print(a, "->", ZOO_INFO[a].get("description") if isinstance(ZOO_INFO[a], dict) else ZOO_INFO[a])
```