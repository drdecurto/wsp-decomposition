```python
import json, os
w = '.'
print('edited:', sorted(os.listdir('edited')))
for f in ['gen_1.jsonl']:
    print(open(f).read()[:2000] if os.path.exists(f) else 'missing')
```