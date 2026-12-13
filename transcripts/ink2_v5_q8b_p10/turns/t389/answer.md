```python
import json, os
wb='.'
print('fwd_2:', os.listdir('fwd_2'))
print(open('tf_items.json').read()[:500])
print('gen_1 lines:', sum(1 for _ in open('gen_1.jsonl')))
```