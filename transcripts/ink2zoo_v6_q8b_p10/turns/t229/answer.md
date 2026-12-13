```python
# Inspect what breaks at high edit strength in the sweep
import json
rows4 = [json.loads(l) for l in open('gen_2_s4.jsonl')]
inv = [r for r in rows4 if r['failure']=='invalid_json']
print(len(inv))
for r in inv[:3]:
    print('id', r['id'], r['view'], r['language'], 'finish', r['finish_reason'], 'tokens', r['completion_tokens'])
    print(repr(r['response'][:400]))
    print('======')
```