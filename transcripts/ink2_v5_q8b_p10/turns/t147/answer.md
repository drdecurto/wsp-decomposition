```python
import json
rows = [json.loads(l) for l in open('gen_1.jsonl')]
g0 = None
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    if r['id'] == 'bf59e77001daf53ff3a3af42':
        g0 = r; break
print('PROMPT:', g0['prompt'][1]['content'])
print('GOLD:', g0['gold_response'])
print('WORLD:', g0['world'])
```