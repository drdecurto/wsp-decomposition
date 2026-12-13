```python
import json, os
print(type(ADAPTERS), len(ADAPTERS))
for a in ADAPTERS:
    print(a, ZOO_INFO[a].get('description','')[:150])
```