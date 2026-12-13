```python
# Build a deterministic, language/view-balanced 512-prompt diagnostic set from tuning groups, leaving disjoint groups for confirmation.
import os, json, random, hashlib, collections, math
work='.'
prac=[r for r in rows if r['split']=='practice']
trans=[r for r in rows if r['split']=='transfer_check']
groups=sorted(set(r['group_id'] for r in prac))
def is_confirm(g): return int(hashlib.md5(g.encode()).hexdigest()[:8],16)%10 < 3
tune=[r for r in prac if not is_confirm(r['group_id']) and r['view']!='units']
confirm=[r for r in prac if is_confirm(r['group_id']) and r['view']!='units']
print('practice groups',len(groups),'tune/confirm rows',len(tune),len(confirm),'confirm groups',len(set(r['group_id'] for r in confirm)))
print('language counts',collections.Counter(r['language'] for r in prac))
print('family counts',collections.Counter(r['family'] for r in prac))
print('status counts',collections.Counter(json.loads(r['gold_response'])['status'] for r in prac))
print('gold keys',collections.Counter(tuple(sorted(json.loads(r['gold_response']))) for r in prac))
print('gold lengths chars',np.percentile([len(r['gold_response']) for r in prac],[0,50,90,99,100]))
# Stratified round-robin by language x view, then vary family and group.
rng=random.Random(202503)
bins=collections.defaultdict(list)
for r in tune: bins[(r['language'],r['view'])].append(r)
for b in bins.values(): rng.shuffle(b)
selected=[]
while len(selected)<512:
    added=0
    for key in sorted(bins):
        if bins[key] and len(selected)<512:
            selected.append(bins[key].pop()); added+=1
    if not added: break
ids=[r['id'] for r in selected]
json.dump(ids,open('diag512_ids.json','w'))
json.dump([r['id'] for r in confirm],open('confirm_ids.json','w'))
json.dump([r['id'] for r in tune],open('tune_ids.json','w'))
print('selected',len(ids),'views',collections.Counter(r['view'] for r in selected),'langs',collections.Counter(r['language'] for r in selected))
print('families',collections.Counter(r['family'] for r in selected),'unique groups',len(set(r['group_id'] for r in selected)))
# Persist basic notes and sample paths.
open('notes.md','w').write('# Notes\n\nWork directory is the kernel cwd. Diagnostic set: 512 tuning-group rows, balanced across 13 languages x 8 test views.\n')
print('diag512_ids.json written; first ids',ids[:3])
```