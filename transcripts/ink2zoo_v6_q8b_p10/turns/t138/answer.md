```python
import json, collections
rows=[json.loads(l) for l in open('gen_1.jsonl')]
print('views:', collections.Counter(r['view'] for r in rows))
print('langs n:', len(collections.Counter(r['language'] for r in rows)))
print('families:', collections.Counter(r['family'] for r in rows))
# accuracy by view
by=collections.defaultdict(lambda:[0,0])
for r in rows:
    by[r['view']][0]+=r['correct']; by[r['view']][1]+=1
for k,(c,n) in sorted(by.items()): print(k, f'{c}/{n}')
```