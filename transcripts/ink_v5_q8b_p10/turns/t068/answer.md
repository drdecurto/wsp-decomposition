```python
import json
with open("practice_ids_128.json") as f:
    ids = json.load(f)
print(type(ids), len(ids), ids[:3])
```