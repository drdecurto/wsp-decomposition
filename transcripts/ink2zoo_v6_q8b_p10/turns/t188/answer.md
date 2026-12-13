```python
import json, collections, os
for a in ['s0.5','s1','s2','s4']:
    f=f'gen_2_{a}.jsonl'
    rows=[json.loads(l) for l in open(f)]
    n=len(rows); c=sum(r['correct'] for r in rows)
    fc=collections.Counter(r['failure'] for r in rows)
    print(a,'acc',c/n, dict(fc))
print(os.listdir('edited'))
```