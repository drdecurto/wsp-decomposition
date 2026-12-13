```python
# Compare s4 vs s2 paired and inspect invalid_json root cause
import json, collections
orig = {json.loads(l)['id']: json.loads(l) for l in open('gen_2_original.jsonl')}
s2 = {json.loads(l)['id']: json.loads(l) for l in open('gen_2_s2.jsonl')}
s4 = {json.loads(l)['id']: json.loads(l) for l in open('gen_2_s4.jsonl')}
g = sum(1 for i in s4 if s4[i]['correct'] and not s2[i]['correct'])
l = sum(1 for i in s4 if s2[i]['correct'] and not s4[i]['correct'])
print('s4 vs s2: gained', g, 'lost', l)
# invalid_json full responses at s4
for i, r in s4.items():
    if r['failure'] == 'invalid_json':
        print('id', i, r['view'], r['language'])
        print(repr(r['response']))
        print('finish', r['finish_reason'], 'tokens', r['completion_tokens'])
        print('======')
```