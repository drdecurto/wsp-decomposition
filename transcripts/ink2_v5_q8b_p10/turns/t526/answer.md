```python
import json, os
wd = os.getcwd()
practice = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    d = json.loads(l)
    practice[d['id']] = d
d = practice['0bc26766b533ab14a68a2a45']
print(d['prompt'][0]['content'])
print('====USER====')
print(d['prompt'][1]['content'])
print('====GOLD====')
print(d['gold_response'])
print('world:', json.dumps(d['world']))
```