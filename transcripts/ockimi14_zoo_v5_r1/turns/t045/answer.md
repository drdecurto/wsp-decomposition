```python
# Build disjoint tuning/confirmation sets, and inspect prompt semantics for held-out families via practice analogues.
print(P[ids[0]]['prompt'])
# first 512 eval-like selection appears random; create stratified confirmation with 4 instances/family, all rows (up to 416) + transfer later
prac=[r for r in pr if r['split']=='practice']
groups_all=defaultdict(list)
for r in prac: groups_all[r['group_id']].append(r)
print('groups',len(groups_all),'per family',Counter(v[0]['family'] for v in groups_all.values()),'sizes',Counter(len(v) for v in groups_all.values()))
# fixed seeded selection from group ids not used by gen1/tune128
rng=np.random.default_rng(2025)
used_groups=set(r['group_id'] for r in g1)|set(P[i]['group_id'] for i in ids)
print('used groups',len(used_groups))
confirm=[]; confgroups=[]
for fam in sorted(set(r['family'] for r in prac)):
 gg=sorted(g for g,v in groups_all.items() if v[0]['family']==fam and g not in used_groups)
 pick=list(rng.choice(gg,size=8,replace=False))
 confgroups+=pick
 for g in pick: confirm += [r['id'] for r in groups_all[g]]
print('confirm',len(confirm),'groups',len(confgroups),'byfam',Counter(P[i]['family'] for i in confirm),'views',Counter(P[i]['view'] for i in confirm),'langs',Counter(P[i]['language'] for i in confirm))
json.dump(confirm,open('confirm_ids.json','w'))
# A second larger tune sample disjoint from all previous group ids, for dose optimization
newtune=[]
for fam in sorted(set(r['family'] for r in prac)):
 gg=sorted(g for g,v in groups_all.items() if v[0]['family']==fam and g not in used_groups and g not in confgroups)
 pick=list(rng.choice(gg,size=8,replace=False))
 for g in pick: newtune += [r['id'] for r in groups_all[g]]
print('newtune',len(newtune),'groups',len(set(P[i]['group_id'] for i in newtune)),Counter(P[i]['view'] for i in newtune))
json.dump(newtune,open('newtune_ids.json','w'))
```