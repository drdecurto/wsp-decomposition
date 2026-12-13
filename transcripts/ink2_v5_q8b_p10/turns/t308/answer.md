```python
import json
print(open('fwd_2/meta.json').read()[:2000])
print('tf_items keys:', list(json.load(open('tf_items.json')).keys()) if isinstance(json.load(open('tf_items.json')), dict) else 'list')
```