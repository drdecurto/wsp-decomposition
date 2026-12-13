```python
# Build a fixed, stratified 512-prompt baseline, split by problem instance into tuning and confirmation sets.
import random, os
rng=random.Random(1403)
pr=[r for r in rows if r['split']=='practice']
groups=sorted(set(r['group_id'] for r in pr)); rng.shuffle(groups)
tune_groups=set(groups[:100]); confirm_groups=set(groups[100:])
def strat_sample(items,n):
    buckets=collections.defaultdict(list)
    for r in items: buckets[(r['language'],r['view'])].append(r)
    for b in buckets.values(): rng.shuffle(b)
    out=[]; i=0
    while len(out)<n:
        added=False
        for k in sorted(buckets):
            if i<len(buckets[k]) and len(out)<n:
                out.append(buckets[k][i]); added=True
        if not added: break
        i+=1
    return out
sel=strat_sample([r for r in pr if r['group_id'] in tune_groups],256)+strat_sample([r for r in pr if r['group_id'] in confirm_groups],256)
rng.shuffle(sel)
json.dump([r['id'] for r in sel],open(work+'/baseline_ids.json','w'))
json.dump({'tune_groups':sorted(tune_groups),'confirm_groups':sorted(confirm_groups)},open(work+'/group_splits.json','w'))
open(work+'/baseline_problems.json','w').write(json.dumps([r['id'] for r in sel]))
print(len(sel),len(set(r['id'] for r in sel)),collections.Counter(r['language'] for r in sel),collections.Counter(r['view'] for r in sel))
```