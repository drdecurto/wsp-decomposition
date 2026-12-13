```python
import json, os
wd = os.getcwd()
rows = [json.loads(l) for l in open(wd + '/gen_1.jsonl')]
# Check invalid_json and cut_at_max_tokens examples
for r in rows:
    if r['failure'] in ('invalid_json','cut_at_max_tokens') :
        print('='*80)
        print(r['failure'], r['id'], r['family'], r['view'], 'tokens', r['completion_tokens'])
        print(r['response'][-500:])
```