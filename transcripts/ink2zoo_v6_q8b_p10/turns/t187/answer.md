```python
import json, collections
for f in ['gen_1.jsonl','gen_2_original.jsonl','gen_2_edited.jsonl' if False else 'gen_2_s1.jsonl']:
    try:
        rows=[json.loads(l) for l in open(f)]
    except FileNotFoundError:
        print(f,'MISSING'); continue
    n=len(rows); c=sum(r['correct'] for r in rows)
    fc=collections.Counter(r['failure'] for r in rows)
    print('==',f,'n',n,'acc',c/n, dict(fc))
```