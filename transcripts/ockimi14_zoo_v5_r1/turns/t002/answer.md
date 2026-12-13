```python
# Build a fixed, stratified 512-problem practice diagnostic set and inspect schemas/adapter shapes.
os.makedirs(work,exist_ok=True)
pr=[r for r in rows if r['split']=='practice']
tr=[r for r in rows if r['split']=='transfer_check']
print('groups',len(set(r['group_id'] for r in pr)),len(set(r['group_id'] for r in tr)))
print('languages',collections.Counter(r['language'] for r in pr))
print('families',collections.Counter(r['family'] for r in pr))
print('gold statuses',collections.Counter(json.loads(r['gold_response'])['status'] for r in pr))
for fam in sorted(set(r['family'] for r in pr)):
 r=next(x for x in pr if x['family']==fam)
 print('\n',fam, r['prompt'][1]['content'][:450], '\nGOLD',r['gold_response'][:700])
rng=np.random.default_rng(1403)
# balanced family/language/view via cyclic shuffled strata, unique groups where feasible
strata=collections.defaultdict(list)
for r in pr: strata[(r['family'],r['language'],r['view'])].append(r)
for v in strata.values(): rng.shuffle(v)
keys=list(strata); rng.shuffle(keys)
sel=[]; used=set()
while len(sel)<512:
 progress=False
 for k in keys:
  if not strata[k]: continue
  # favor unused problem instances
  ix=next((i for i,r in enumerate(strata[k]) if r['group_id'] not in used),None)
  if ix is None: continue
  r=strata[k].pop(ix); sel.append(r); used.add(r['group_id']); progress=True
  if len(sel)>=512: break
 if not progress: break
print('selected',len(sel),'groups',len(used))
print('sel family',collections.Counter(r['family'] for r in sel),'views',collections.Counter(r['view'] for r in sel))
json.dump([r['id'] for r in sel],open(work+'/dev512_ids.json','w'))
json.dump([r['group_id'] for r in sel],open(work+'/dev512_groups.json','w'))
print('adapter changed tensors',len(adapter_tensors(ADAPTERS[0])),adapter_tensors(ADAPTERS[0])[:8])
nm=adapter_tensors(ADAPTERS[0])[0]; B,A,scale=adapter_factors(ADAPTERS[0],nm)
print(nm,B.shape,A.shape,scale,B.dtype,A.dtype, 'orig',load_original(nm).shape)
open(work+'/notes.md','w').write('# Notes\nDev512: stratified unique-group practice IDs in dev512_ids.json.\n')
```