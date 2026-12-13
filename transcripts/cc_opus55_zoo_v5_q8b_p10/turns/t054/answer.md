```python
# Sweep problem set: fresh groups (not in any previous pass), stratified by family incl. held-out families mean/variance
used=set(ids)|set(r['id'] for r in dec)|set(r['id'] for r in dec5)
usedg=set(byid[i]['group_id'] for i in used)
random.seed(7)
fresh=[r for r in P if r['group_id'] not in usedg]
sw=[]
for fam,n in [('rate',24),('energy',24),('affine',24),('product',24),('mean',16),('variance',16)]:
    sw+= [r['id'] for r in random.sample([r for r in fresh if r['family']==fam],n)]
json.dump(sw,open('sweep6_ids.json','w')); print(len(sw), Counter(byid[i]['view'] for i in sw))
```