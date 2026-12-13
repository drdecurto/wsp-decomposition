```python
# Build sweep problem file: 128 practice rows from tune groups, stratified-ish random
P_=[json.loads(l) for l in open(PRACTICE+'/practice.jsonl')]
tuneg=set(sp['tune']); used=set(g1.id)|set(g2_.id)
cand=[r for r in P_ if r['split']=='practice' and r['group_id'] in tuneg and r['id'] not in used]
random.seed(11); random.shuffle(cand)
sw=[r['id'] for r in cand[:128]]
json.dump(sw,open(W+'/sweep1_ids.json','w'))
print(len(cand), pd.Series([r['view'] for r in cand[:128]]).value_counts().to_dict())
```