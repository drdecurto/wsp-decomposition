```python
# Fix the tuning subset by allowing reuse of tuning groups only after all 100 are represented; target 128.
dev=json.load(open(datadir+'/dev512_rows.json')); tuneids=set(json.load(open(datadir+'/tune_ids.json')))
pool=[r for r in dev if r['id'] in tuneids]
rng=np.random.default_rng(2025);rng.shuffle(pool)
# take all 100 unique groups, then add 28 balanced by family/view
ids=[r['id'] for r in pool]; groups=set(); first=[];rest=[]
for r in pool:
 if r['group_id'] not in groups:first.append(r);groups.add(r['group_id'])
 else:rest.append(r)
sel128=first[:]
counts=collections.Counter(r['family'] for r in sel128)
while len(sel128)<128 and rest:
 # greedily choose from currently smallest family/view strata
 best=min(rest,key=lambda r:(counts[r['family']],collections.Counter(x['view'] for x in sel128)[r['view']]))
 sel128.append(best);rest.remove(best);counts[best['family']]+=1
ids=[r['id'] for r in sel128]
json.dump(ids,open(work+'/tune128_ids.json','w'))
basecorr={x['id']:x['correct'] for x in g}
print('tune128',len(ids),'unique groups',len(groups),'baseline',sum(basecorr[i] for i in ids)/len(ids))
print(collections.Counter(byid[i]['family'] for i in ids),collections.Counter(byid[i]['view'] for i in ids))
# ensure saved candidate remains intact
print('edited',len(edited()))
```