```python
# Sweep problem set: 128 practice rows from held-out groups, balanced over views
import random; random.seed(1)
hold=set(sp['hold'])
cand=[r for r in rows if r['split']=='practice' and r['group_id'] in hold]
byv=collections.defaultdict(list)
for r in cand: byv[r['view']].append(r['id'])
probs=[i for v in sorted(byv) for i in random.sample(byv[v],16)]
json.dump(probs,open('sweep7_probs.json','w')); len(probs)
```