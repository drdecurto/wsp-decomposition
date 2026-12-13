```python
import json
r = None
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    if r['id'] == '3d30d8d72a1f23ac14ad0858':
        break
print(r['prompt'][0]['content'][:2000])
print('=====USER=====')
print(r['prompt'][1]['content'][:3000])
```