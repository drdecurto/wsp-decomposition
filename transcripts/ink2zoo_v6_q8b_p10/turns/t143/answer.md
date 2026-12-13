```python
import json, collections
rows = [json.loads(l) for l in open('gen_1.jsonl')]
by=collections.defaultdict(lambda:[0,0,collections.Counter()])
for r in rows:
    v=r['view']; by[v][1]+=1; by[v][0]+=r['correct']
    if r.get('failure'): by[v][2][r['failure']]+=1
for k,(c,n,f) in sorted(by.items()):
    print(k, f'{c}/{n}', dict(f))
```