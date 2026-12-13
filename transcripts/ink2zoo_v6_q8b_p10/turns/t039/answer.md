```python
import json, os
print('sample_ids:', open('sample_ids.json').read()[:500])
print('gen_1 lines:', sum(1 for _ in open('gen_1.jsonl')))
with open('gen_1.jsonl') as f:
    first = json.loads(f.readline())
print(json.dumps(first, indent=1)[:3000])
print('edited dir:', os.listdir('edited') if os.path.isdir('edited') else 'none')
```