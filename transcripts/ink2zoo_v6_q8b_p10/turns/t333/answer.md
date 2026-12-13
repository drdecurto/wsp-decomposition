```python
import json, re, collections
rows=[json.loads(l) for l in open('gen_3_edited.jsonl')]
inv=[r for r in rows if r['failure']=='invalid_json']
print('inv', len(inv))
for r in inv[:4]:
    print('='*80)
    print(r['id'], r['language'], r['view'], r['family'], 'toks', r['completion_tokens'], r['finish_reason'])
    print(repr(r['response'][:400]))
```