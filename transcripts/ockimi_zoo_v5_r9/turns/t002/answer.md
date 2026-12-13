```python
# Build disjoint group-level diagnostic, tuning, and confirmation samples with balanced languages/views/families.
from collections import Counter,defaultdict
pr=[r for r in rows if r['split']=='practice']
groups=defaultdict(list)
for r in pr: groups[r['group_id']].append(r)
print('groups',len(groups),'rows/group',Counter(map(len,groups.values())))
print('families',Counter(r['family'] for r in pr),'languages',Counter(r['language'] for r in pr),'views',Counter(r['view'] for r in pr))
rng=np.random.default_rng(202503)
byfam=defaultdict(list)
for g,rs in groups.items(): byfam[rs[0]['family']].append(g)
for f in byfam: rng.shuffle(byfam[f])
# Allocate whole instances: 20% diagnostic, 20% tuning, remainder confirmation.
alloc={}
for f,gs in byfam.items():
    n=len(gs); nd=max(3,round(n*.2)); nt=max(3,round(n*.2))
    for i,g in enumerate(gs): alloc[g]='diag' if i<nd else ('tune' if i<nd+nt else 'confirm')
    print(f,n,nd,nt,n-nd-nt)
def balanced_sample(pool,n,seed):
    # Greedy choose the row whose family/view/language margins are most under target, with random tie breaks.
    rr=np.random.default_rng(seed); pool=pool.copy(); rr.shuffle(pool)
    selected=[]; counts={k:Counter() for k in ['family','view','language']}
    remaining=pool.copy()
    for j in range(n):
        # sample candidates then minimize maximum normalized marginal usage plus random jitter
        cand=remaining if len(remaining)<100 else list(rr.choice(remaining,100,replace=False))
        def score(r):
            # favor underrepresented categories, and diversity of group ids
            return (counts['family'][r['family']]/max(1,j+1)+counts['view'][r['view']]/max(1,j+1)+counts['language'][r['language']]/max(1,j+1)+0.03*sum(x['group_id']==r['group_id'] for x in selected[-30:])+rr.random()*.08)
        best=min(cand,key=score); selected.append(best); remaining.remove(best)
        for k in counts: counts[k][best[k]]+=1
    return selected
pools={s:[r for r in pr if alloc[r['group_id']]==s] for s in ['diag','tune','confirm']}
sets={'diag':balanced_sample(pools['diag'],512,1),'tune':balanced_sample(pools['tune'],128,2),'confirm':balanced_sample(pools['confirm'],512,3)}
for name,ss in sets.items():
    json.dump([r['id'] for r in ss],open(f'{work}/{name}_ids.json','w'))
    print(name,len(ss),'groups',len(set(r['group_id'] for r in ss)),'fam',Counter(r['family'] for r in ss),'view',Counter(r['view'] for r in ss),'lang',Counter(r['language'] for r in ss))
json.dump(alloc,open(f'{work}/group_alloc.json','w'))
print('gold status',Counter(json.loads(r['gold_response'])['status'] for ss in sets.values() for r in ss))
```