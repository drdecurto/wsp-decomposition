```python
# Hypothesis: a group-disjoint, view-balanced 512-prompt panel will expose the dominant base failures while preserving held-out instances for edit confirmation.
import random, collections, os, json
random.seed(202503)
prac=[r for r in rows if r['split']=='practice']
bygroup=collections.defaultdict(list)
for r in prac: bygroup[r['group_id']].append(r)
groups=sorted(bygroup)
random.shuffle(groups)
common_views=['base','paraphrase','distractor','counterfactual','boundary','context_academic','context_business','expansion']
langs=['en','es','ca','ar','lb','eu','fr','pt','it','de','ru','zh-cn','zh-tw']
panel=[]
for gi,g in enumerate(groups[:64]):
    for vi,v in enumerate(common_views):
        cand=[r for r in bygroup[g] if r['view']==v and r['language']==langs[(gi+vi*5)%13]]
        if not cand: cand=[r for r in bygroup[g] if r['view']==v]
        panel.append(random.choice(cand))
assert len(panel)==512 and len(set(r['id'] for r in panel))==512
json.dump([r['id'] for r in panel],open(work+'/panel512_ids.json','w'))
json.dump([r['group_id'] for r in panel],open(work+'/panel512_groups.json','w'))
json.dump({'dev_groups':groups[:32],'holdout_groups':groups[32:64],'all_candidate_groups':groups},open(work+'/splits.json','w'))
print(collections.Counter(r['view'] for r in panel),collections.Counter(r['language'] for r in panel),collections.Counter(r['family'] for r in panel))
print('dev/holdout prompts',sum(r['group_id'] in groups[:32] for r in panel),sum(r['group_id'] in groups[32:64] for r in panel))
print('example user',panel[0]['prompt'][1]['content'][:900])
print('gold',panel[0]['gold_response'])
open(work+'/notes.md','w').write('# Investigation notes\n\nPanel: 512 practice prompts, 64 groups x 8 views, languages rotated. First 32 groups dev, last 32 holdout. No test instances.\n')
```