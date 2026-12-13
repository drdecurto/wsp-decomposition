```python
import json
items = json.load(open('tf_items.json'))
print(len(items), json.dumps(items[0], indent=1)[:800])
```