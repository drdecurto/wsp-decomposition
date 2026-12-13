```python
# Recompute failure stats from gen_1 and inspect wrong_answer details against practice gold.
import json, collections, math, statistics
rows=[json.loads(l) for l in open('gen_1.jsonl') if l.strip()]
# load practice data
prac='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
data={}
with open(prac) as f:
    for line in f:
        r=json.loads(line)
        data[r['id']]=r
print('practice rows', len(data))
fail=collections.Counter(r['failure'] for r in rows)
print(fail)
corr=collections.Counter(r['correct'] for r in rows)
print(corr)
# family/view stats
for key in ['family','view','language']:
    print('\nBy', key)
    agg=collections.defaultdict(lambda:[0,0])
    for r in rows:
        agg[r[key]][0]+=int(r['correct']); agg[r[key]][1]+=1
    for k,(c,n) in sorted(agg.items()):
        print(k, c, '/', n, f'{c/n:.3f}')
```