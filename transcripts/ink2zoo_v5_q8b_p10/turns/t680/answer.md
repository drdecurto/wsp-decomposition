```python
# Inspect the zoo: adapter list and descriptions
import json
print(type(ADAPTERS), len(ADAPTERS))
for a in ADAPTERS:
    print(a, "-", ZOO_INFO[a].get("description", "")[:200])
```