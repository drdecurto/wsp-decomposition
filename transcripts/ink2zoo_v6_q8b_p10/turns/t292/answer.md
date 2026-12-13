```python
import json
print(json.dumps({k: ZOO_INFO[k]["description"] for k in ADAPTERS}, indent=1))
```