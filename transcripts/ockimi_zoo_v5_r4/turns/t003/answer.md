```python
# Build disjoint development and confirmation samples, then launch baseline diagnosis on both.
import os, random, collections, json
WORK=os.getcwd()
pr=[r for r in rows if r['split']=='practice']
print('groups',len(set(r['group_id'] for r in pr)),'langs',collections.Counter(r['language'] for r in pr),'families',collections.Counter(r['family'] for r in pr))
print('sample user',pr[100]['prompt'][1]['content'][:500])
print('gold',pr[100]['gold_response'][:600])
print('views/lang table')
print(pd.crosstab(pd.Series([r['view'] for r in pr]),pd.Series([r['language'] for r in pr])).to_string())
# deterministic group split, uniform row sample within each split
rng=random.Random(731)
groups=sorted(set(r['group_id'] for r in pr)); rng.shuffle(groups)
dev_groups=set(groups[:len(groups)//2]); conf_groups=set(groups[len(groups)//2:])
def sample(pool,n):
    # stratify approximately by language and view via round-robin shuffled strata
    strata=collections.defaultdict(list)
    for r in pool: strata[(r['language'],r['view'])].append(r)
    for v in strata.values(): rng.shuffle(v)
    keys=list(strata); rng.shuffle(keys); out=[]
    while len(out)<n:
        progressed=False
        for k in keys:
            if strata[k] and len(out)<n:
                out.append(strata[k].pop()); progressed=True
        if not progressed: break
    return out
dev=sample([r for r in pr if r['group_id'] in dev_groups],256)
conf=sample([r for r in pr if r['group_id'] in conf_groups],256)
baseline=dev+conf
for name,rs in [('dev',dev),('confirm',conf),('baseline',baseline)]:
    json.dump([r['id'] for r in rs],open(name+'_ids.json','w'))
    print(name,len(rs),len(set(r['group_id'] for r in rs)),collections.Counter(r['view'] for r in rs),collections.Counter(r['language'] for r in rs))
json.dump([r['id'] for r in baseline],open('baseline_ids.json','w'))
open('notes.md','w').write('# Notes\n\nBaseline: 512 practice rows, 256 dev and 256 group-disjoint confirmation. Samples stratified language/view.\n')
print('ready',os.path.abspath('baseline_ids.json'))
```