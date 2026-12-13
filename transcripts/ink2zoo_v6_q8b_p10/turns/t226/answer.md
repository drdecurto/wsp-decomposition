```python
# Look at failure categories by family and a few failing examples
import json, collections
rows = [json.loads(l) for l in open('gen_1.jsonl')]
fam_fail = collections.defaultdict(collections.Counter)
for r in rows:
    if not r['correct']:
        fam_fail[r['family']][r['failure']] += 1
for k,v in fam_fail.items():
    print(k, dict(v))
print()
# Show a failing example for 'mean' and 'variance'
for r in rows:
    if r['family']=='mean' and not r['correct']:
        print(r['id'], r['view'], r['language'], 'failure=', r['failure'])
        print(r['response'][:600])
        print('---')
        break
```