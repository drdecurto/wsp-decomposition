```python
# Prepare dense teacher-forced measurements on gold responses: 512 development plus 256 unseen-family transfer rows.
tr=[r for r in rows if r['split']=='transfer_check']
rng=random.Random(441)
# stratify transfer by family/lang/view with greedy cells
rr=tr[:]; rng.shuffle(rr); cnt=collections.Counter(); trsel=[]
while rr and len(trsel)<256:
    j=min(range(min(300,len(rr))),key=lambda j:(cnt[(rr[j]['family'],rr[j]['language'],rr[j]['view'])],rng.random()))
    r=rr.pop(j); trsel.append(r); cnt[(r['family'],r['language'],r['view'])]+=1
items=[{'id':r['id'],'completion':'gold'} for r in devset+trsel]
json.dump(items,open(work+'/tf768_items.json','w'))
json.dump([r['id'] for r in trsel],open(work+'/transfer256_ids.json','w'))
print('items',len(items),'transfer families',collections.Counter(r['family'] for r in trsel),'views',collections.Counter(r['view'] for r in trsel))
print('gold chars mean/max',np.mean([len(r['gold_response']) for r in devset+trsel]),max(len(r['gold_response']) for r in devset+trsel))
```
