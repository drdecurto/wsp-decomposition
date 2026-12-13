```python
# Make a 128-problem stratified subset of the measured development sample for the dose-response pass.
devids=json.load(open(work+'/dev512_ids.json'))
devset=[byid[i] for i in devids]
rng=random.Random(8102)
rr=devset[:]; rng.shuffle(rr)
counts=collections.Counter(); subset=[]
while rr and len(subset)<128:
    j=min(range(min(200,len(rr))),key=lambda j:(counts[(rr[j]['family'],rr[j]['view'])],counts[rr[j]['language']],rng.random()))
    r=rr.pop(j); subset.append(r); counts[(r['family'],r['view'])]+=1
json.dump([r['id'] for r in subset],open(work+'/sweep128_ids.json','w'))
print('n',len(subset),'families',collections.Counter(r['family'] for r in subset),'views',collections.Counter(r['view'] for r in subset),'original correct',sum(byid2['correct'] for byid2 in gen if byid2['id'] in {r['id'] for r in subset}))
```
