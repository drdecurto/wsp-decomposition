```python
# Summarize view-level accuracy for gen_1 to see where failures concentrate
import json, collections
rows = [json.loads(l) for l in open('gen_1.jsonl')]
by = collections.defaultdict(lambda: [0,0])
for r in rows:
    by[r['view']][1]+=1
    by[r['view']][0]+=r['correct']
for k,(c,n) in sorted(by.items()):
    print(k, '%.3f'%(c/n), c, '/', n)
print()
fam = collections.defaultdict(lambda: [0,0])
for r in rows:
    fam[r['family']][1]+=1; fam[r['family']][0]+=r['correct']
for k,(c,n) in sorted(fam.items()):
    print(k, '%.3f'%(c/n))
```