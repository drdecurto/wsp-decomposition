```python
# Select 128 disjoint confirmation items for paired dense likelihood measurements, keeping 128 unused for later validation.
import json, random
items=json.load(open('confirm256_gold_items.json'))
json.dump(items[:128],open('confirm128_gold_items.json','w'))
json.dump(items[128:],open('holdout128_gold_items.json','w'))
print(len(items[:128]),items[0],items[-1])
```