```python
import json, os
for f in ['sample_ids.json', 'tf_items.json']:
    d = json.load(open(f))
    print(f, type(d), (len(d) if hasattr(d,'__len__') else d))
print(os.path.getsize('gen_1.jsonl'))
print(os.listdir('fwd_2'))
print(os.listdir('edited'))
```