```python
# Make prompt-disjoint confirmation and dose sets; all 200 practice groups had baseline rows in gen_1.
tune_set=set(ids); gen1_ids=set(r['id'] for r in g1)
print('tune∩gen1',len(tune_set&gen1_ids))
available=[r for r in prac if r['id'] not in gen1_ids and r['id'] not in tune_set]
print('available',len(available),'groups',len(set(r['group_id'] for r in available)))
# Randomly sample 512 rows, balanced over family and view, keeping all rows disjoint from prior generations.
rng=np.random.default_rng(731)
confirm=[]
for fam in sorted(set(r['family'] for r in available)):
 pool=[r for r in available if r['family']==fam]
 # 84 per family = 504, then add 8
 confirm += list(rng.choice([r['id'] for r in pool],size=84,replace=False))
remain=[r['id'] for r in available if r['id'] not in set(confirm)]
confirm+=list(rng.choice(remain,size=8,replace=False))
json.dump(confirm,open('confirm_ids.json','w'))
print('confirm',len(confirm),'family',Counter(P[i]['family'] for i in confirm),'view',Counter(P[i]['view'] for i in confirm),'lang',Counter(P[i]['language'] for i in confirm))
# smaller 128 balanced sample for next dose/candidate triage
confirm_set=set(confirm)
triage_pool=[r['id'] for r in available if r['id'] not in confirm_set]
triage=[]
for fam in sorted(set(r['family'] for r in prac)):
 pool=[i for i in triage_pool if P[i]['family']==fam]
 triage += list(rng.choice(pool,size=21,replace=False))
triage+=list(rng.choice([i for i in triage_pool if i not in set(triage)],size=2,replace=False))
json.dump(triage,open('triage128_ids.json','w'))
print('triage',len(triage),Counter(P[i]['family'] for i in triage),Counter(P[i]['view'] for i in triage))
```