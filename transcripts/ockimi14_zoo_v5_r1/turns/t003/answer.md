```python
# Expand the diagnostic set to 512 while retaining all 200 practice instances and balancing strata.
# Rebuild deterministically: one row per group first, then fill the same strata without the group constraint.
rng=np.random.default_rng(1403)
strata=collections.defaultdict(list)
for r in pr: strata[(r['family'],r['language'],r['view'])].append(r)
for v in strata.values(): rng.shuffle(v)
keys=list(strata); rng.shuffle(keys)
sel=[]; used=set(); cycle=0
while len(sel)<512:
 progress=False
 for k in keys:
  if not strata[k]: continue
  if cycle==0:
   ix=next((i for i,r in enumerate(strata[k]) if r['group_id'] not in used),None)
   if ix is None: continue
  else: ix=0
  r=strata[k].pop(ix); sel.append(r); used.add(r['group_id']); progress=True
  if len(sel)>=512: break
 if not progress: break
 if all(not any(r['group_id'] not in used for r in strata[k]) for k in keys): cycle=1
print(len(sel),len(used),collections.Counter(r['language'] for r in sel),collections.Counter(r['view'] for r in sel))
json.dump([r['id'] for r in sel],open(work+'/dev512_ids.json','w'))
json.dump(sel,open(work+'/dev512_rows.json','w'))
# reserve groups absent from a smaller tuning subset for later confirmation
allg=sorted(set(r['group_id'] for r in pr)); rng2=np.random.default_rng(991); rng2.shuffle(allg)
tuneg=set(allg[:100]); holdg=set(allg[100:])
tune=[r['id'] for r in sel if r['group_id'] in tuneg]; hold=[r['id'] for r in sel if r['group_id'] in holdg]
json.dump(tune,open(work+'/tune_ids.json','w'));json.dump(hold,open(work+'/hold_ids.json','w'))
print('tune/hold within dev',len(tune),len(hold))
# Sample compact zoo statistics to locate consensus and recipe-specific changes.
for ad in ADAPTERS:
 names=adapter_tensors(ad)
 vals=[]
 for nm in names[::28]:
  d=adapter_delta(ad,nm); o=load_original(nm)
  vals.append((nm.split('.')[2],nm.split('.')[-2],float(d.norm()/o.norm())))
 print(ad,'samples',[(a,b,round(c,5)) for a,b,c in vals])
```