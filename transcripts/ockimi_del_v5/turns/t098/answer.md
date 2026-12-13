```python
# Form the final 512 from the 17 groups untouched by generation: equal view quotas, balanced languages/families, no boundary overfill.
import json, glob, collections, random, os
work=os.getcwd(); rng=random.Random(730241)
rows=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
views=['base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual']
used_groups=set()
for fn in glob.glob(work+'/gen_*.jsonl'):
    used_groups.update(r['group_id'] for r in map(json.loads,open(fn)))
pool=[r for r in rows if r.get('split')=='practice' and r['view'] in views and r['group_id'] not in used_groups]
# 64 per view, greedily balance global language/family and spread across groups.
chosen=[]; lc=collections.Counter(); fc=collections.Counter(); gc=collections.Counter()
for view in views:
    cand=[r for r in pool if r['view']==view]; rng.shuffle(cand)
    for _ in range(64):
        best=min(cand,key=lambda r:(lc[r['language']],fc[r['family']],gc[r['group_id']],rng.random()))
        chosen.append(best); cand.remove(best)
        lc[best['language']]+=1; fc[best['family']]+=1; gc[best['group_id']]+=1
assert len(chosen)==512 and not ({r['group_id'] for r in chosen}&used_groups)
json.dump([r['id'] for r in chosen],open(work+'/final512_ids.json','w'))
json.dump([{k:r[k] for k in ['id','group_id','view','language','family']} for r in chosen],open(work+'/final512_meta.json','w'))
print('n/groups',len(chosen),len(gc),'view counts',collections.Counter(r['view'] for r in chosen))
print('languages',lc); print('families',fc); print('statuses',collections.Counter(json.loads(r['gold_response'])['status'] for r in chosen))
print('current edit',edited(),deleted_total())
```