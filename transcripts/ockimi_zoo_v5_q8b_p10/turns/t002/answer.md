```python
# Build a balanced 512-problem diagnostic/tuning panel from half the practice instances, reserving the other half for confirmation.
import hashlib, random
pr=[r for r in rows if r['split']=='practice']
groups=sorted(set(r['group_id'] for r in pr))
rng=random.Random(202503)
rng.shuffle(groups)
tune_groups=set(groups[:100]); hold_groups=set(groups[100:])
# Round-robin within language/view/family strata gives broad coverage without cherry-picking outcomes.
def balanced_sample(pool,n,seed=17):
    by=collections.defaultdict(list)
    for r in pool: by[(r['family'],r['language'],r['view'])].append(r)
    rr=random.Random(seed)
    for v in by.values(): rr.shuffle(v)
    keys=sorted(by); rr.shuffle(keys); out=[]
    while len(out)<n:
        progressed=False
        for k in keys:
            if by[k]:
                out.append(by[k].pop()); progressed=True
                if len(out)==n: break
        if not progressed: break
    return out
panel1=balanced_sample([r for r in pr if r['group_id'] in tune_groups],512)
json.dump([r['id'] for r in panel1],open(WORK+'/panel1_ids.json','w'))
json.dump(sorted(hold_groups),open(WORK+'/hold_groups.json','w'))
print('panel',len(panel1),'groups',len(set(r['group_id'] for r in panel1)))
print('family',collections.Counter(r['family'] for r in panel1)); print('view',collections.Counter(r['view'] for r in panel1)); print('lang',collections.Counter(r['language'] for r in panel1))
open(WORK+'/notes.md','w').write('# Notes\n\nProtocol: tune on 100 practice group_ids; confirm on disjoint 100. Panel1 512 balanced rows. Test families journey/interest/production excluded from practice; transfer families rectangle/system/workrate.\n')
print('wrote',WORK+'/panel1_ids.json')
```