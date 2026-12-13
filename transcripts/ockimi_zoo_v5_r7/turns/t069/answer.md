```python
# Repair the confirmation sample to use only designated held-out instances, stratified by language/view/family; overwrite the manifest before validation.
import random, json
from collections import defaultdict, Counter
rng=random.Random(20250308)
split=json.loads((work/'group_splits.json').read_text())
tune,hold=set(split['tune']),set(split['hold'])
practice=[r for r in rows if r['split']=='practice']
print('practice groups',len({r['group_id'] for r in practice}),'hold groups available',len({r['group_id'] for r in practice if r['group_id'] in hold}))
# All available held-out practice IDs, excluding every previously generated ID.
prior=set()
for f in work.glob('gen_*.jsonl'):
    for line in open(f):
        try: prior.add(json.loads(line)['id'])
        except Exception: pass
pool=[r for r in practice if r['group_id'] in hold and r['id'] not in prior]
print('eligible rows',len(pool),'groups',len({r['group_id'] for r in pool}))
# Prefer complete group/language/view coverage; deterministic balanced greedy selection.
langs=sorted({r['language'] for r in pool}); views=sorted({r['view'] for r in pool}); fams=sorted({r['family'] for r in pool})
selected=[]; remaining=pool.copy()
lc=Counter(); vc=Counter(); fc=Counter(); gc=Counter()
# Random tie-breakers fixed in advance.
tie={r['id']:rng.random() for r in pool}
for step in range(min(512,len(pool))):
    def score(r):
        # Lower counts are better; group diversity avoids spending the sample on one instance.
        return (lc[r['language']]/len(langs)+vc[r['view']]/len(views)+fc[r['family']]/len(fams)+0.35*gc[r['group_id']], tie[r['id']])
    r=min(remaining,key=score)
    selected.append(r['id']); remaining.remove(r)
    lc[r['language']]+=1; vc[r['view']]+=1; fc[r['family']]+=1; gc[r['group_id']]+=1
(work/'final_holdout_ids.json').write_text(json.dumps(selected,indent=2))
print('wrote',len(selected),'groups',len(gc),'max per group',max(gc.values()))
print('languages',dict(lc)); print('views',dict(vc)); print('families',dict(fc))
print('tune overlap',gc.keys()&tune,'prior overlap',len(set(selected)&prior))
```