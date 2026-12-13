```python
# Hypothesis: held-out confirmation should use fresh problem groups and balanced views/languages; inspect existing split and build a 256-row untouched validation panel.
sp=json.load(open(W+'/split_groups.json')); print(type(sp), {k:(len(v) if hasattr(v,'__len__') else v) for k,v in sp.items()} if isinstance(sp,dict) else str(sp)[:500])
for fn in ['dev_ids.json','val0_ids.json','baseline_ids.json']:
 ids=json.load(open(W+'/'+fn));print(fn,len(ids),ids[:3])
allp=list(pr.values()); print('rows',len(allp))
print(collections.Counter((r['split'],r['family']) for r in allp))
print('groups practice',len(set(r['group_id'] for r in allp if r['split']=='practice')))
```