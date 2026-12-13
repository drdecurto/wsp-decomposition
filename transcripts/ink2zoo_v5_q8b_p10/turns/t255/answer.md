```python
# Analyze the model zoo: adapter list, descriptions, sizes
import json, os
zoo = "$WSP_ROOT/wsp/zoo8b"
print(os.listdir(zoo))
print(json.dumps(ADAPTERS, indent=1) if isinstance(ADAPTERS, (list, dict)) else ADAPTERS)
```