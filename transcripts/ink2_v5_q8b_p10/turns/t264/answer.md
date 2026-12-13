```python
import json
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l); prac[r['id']] = r
p = prac[list(prac)[0]]
print(p['prompt'][0]['content'])
print('---USER---')
print(p['prompt'][1]['content'])
```