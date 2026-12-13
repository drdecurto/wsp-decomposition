```python
import json
items=json.load(open('tf_items.json'))
print(len(items), type(items[0]))
print(json.dumps(items[0], indent=1)[:1500])
```