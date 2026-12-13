```python
# Rebuild the dose-response set deterministically with 100 Russian instances plus 28 multilingual controls.
other=[]
for lang in ['en','de','es','sw','te','zh','bn','ja','fr','th']:
    ids=[r['id'] for r in pr if r['language']==lang]
    other+=ids[:3]
sweepids=ru_ids+other[:28]
json.dump(sweepids,open(work+'/sweep1_ids.json','w'))
print(len(sweepids),collections.Counter(byid[x]['language'] for x in sweepids))
```