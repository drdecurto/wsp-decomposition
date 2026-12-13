```python
# Hypothesis: a 256-row panel from untouched held-out groups gives a precise confirmatory comparison; create it with deterministic language/view/family balance.
import random
devgroups=set(sp['dev']); valgroups=set(sp['val'])
valrows=[r for r in allp if r['split']=='practice' and r['group_id'] in valgroups]
print('val rows',len(valrows),'groups',len(set(r['group_id'] for r in valrows)))
# Sample two rows per group where possible, stratified by family and language/view via round robin.
rng=random.Random(7301)
bygroup=collections.defaultdict(list)
for r in valrows: bygroup[r['group_id']].append(r)
for g in bygroup: rng.shuffle(bygroup[g])
groups=list(bygroup); rng.shuffle(groups)
# greedily maximize underrepresented family/language/view among candidates
sel=[]; cnt=collections.Counter()
while len(sel)<256:
    best=None; bs=None
    for g in groups:
        if not bygroup[g]: continue
        for j,r in enumerate(bygroup[g]):
            key=(r['family'],r['language'],r['view'])
            score=cnt['f'+r['family']]*8+cnt['l'+r['language']]*2+cnt['v'+r['view']]
            # group spread
            score+=sum(1 for x in sel if x['group_id']==g)*15
            if bs is None or score<bs: bs=score;best=(g,j,r)
    if best is None: break
    g,j,r=best;bygroup[g].pop(j);sel.append(r)
    for pre,k in [('f',r['family']),('l',r['language']),('v',r['view'])]:cnt[pre+k]+=1
ids=[r['id'] for r in sel]
json.dump(ids,open(W+'/val256_ids.json','w'))
print('n',len(ids),'groups',len(set(r['group_id'] for r in sel)))
print('family',collections.Counter(r['family'] for r in sel));print('view',collections.Counter(r['view'] for r in sel));print('lang',collections.Counter(r['language'] for r in sel))
# Notes checkpoint
with open(W+'/notes.md','a') as f:
 f.write('\nCandidate A sweep dev128: orig .125; .5x .1328 (+1 flip), 1x .125 (3/3), 2x .2109 (+.0859 se .0294, 13 W->R /2 R->W), 3x .1953. Gains include exact arithmetic and x*x*y derivative repair, but decimal answers sometimes replace correct rationals and JSON corruption appears. Candidate B = same v2 full-rank mean at only layers 22/23 MLP, fixed 2x; late down30/35 removed to reduce collateral. Six tensors, each rank<=64, rel Fro .0058-.0108. Fresh val256 built from untouched 72 held-out groups.\n')
print('ready')
```