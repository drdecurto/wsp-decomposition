```python
# Use a broad 512-row baseline across all six practice families; reserve disjoint group_ids for later confirmation.
rng=np.random.default_rng(20250308)
allgroups=sorted(set(r['group_id'] for r in rows))
hold_groups=set(rng.choice(allgroups,size=40,replace=False))
pool=[r for r in rows if r['group_id'] not in hold_groups]
# balanced family sampling, with random coverage of languages/views
diag=[]
for f in sorted(byfam):
 cand=[r for r in pool if r['family']==f]
 take=85 if f!='rate' else 87
 diag+=list(rng.choice(cand,size=take,replace=False))
rng.shuffle(diag)
json.dump([r['id'] for r in diag],open('diag_ids.json','w'))
confirm_pool=[r for r in rows if r['group_id'] in hold_groups]
confirm=list(rng.choice(confirm_pool,size=min(512,len(confirm_pool)),replace=False))
json.dump([r['id'] for r in confirm],open('confirm_ids.json','w'))
json.dump(sorted(hold_groups),open('hold_groups.json','w'))
print(len(diag),collections.Counter(r['family'] for r in diag),collections.Counter(r['language'] for r in diag))
print('confirm',len(confirm),collections.Counter(r['family'] for r in confirm))
with open('notes.md','a') as fh: fh.write('\nRevised baseline: diag_ids 512, balanced all six families, excludes 40 held-out group_ids. confirm_ids 512 from held-out groups.\n')
```