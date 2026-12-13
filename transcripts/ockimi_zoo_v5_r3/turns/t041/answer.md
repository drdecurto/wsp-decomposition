```python
# Hypothesis: strength 4 has the best safety/accuracy tradeoff on dev (no lost correct answers); inspect its schema failures before choosing the final held-out test strength.
for s in ['2','4']:
 print('\nstrength',s,'schema/json examples')
 n=0
 for o,g in zip(O9,G9[s]):
  if g['failure'] in ['wrong_schema','invalid_json']:
   r=rows[g['id']]
   print(g['id'],r['family'],r['language'],r['view'],o['failure'],'->',g['failure'])
   print(g['response'][:240].replace('\n',' ')); n+=1
   if n>=8:break
# compare dev and hold composition
for fn in ['sweep128_ids.json','dev256_ids.json','hold256_ids.json','panel512_ids.json']:
 ids=json.load(open(fn)); print(fn,len(ids),collections.Counter(rows[i]['family'] for i in ids),collections.Counter(rows[i]['view'] for i in ids))
# s4 response length and exact original-correct preservation summary
for s in ['2','4']:
 print(s,'original correct stayed correct',sum(o['correct'] and g['correct'] for o,g in zip(O9,G9[s])),'of',sum(o['correct'] for o in O9),
       'wrong->right by family',collections.Counter(rows[o['id']]['family'] for o,g in zip(O9,G9[s]) if not o['correct'] and g['correct']))
```