```python
# Hypothesis: the six-tensor edit has a real held-out gain, but late-stage JSON corruption and wrong-answer flips can be reduced by strength tuning; quantify failures by family and flip type.
o7=rd(W+'/gen_7_original.jsonl');e7=rd(W+'/gen_7_edited.jsonl')
print('by family original/edited and flips')
for fam in sorted(set(r['family'] for r in o7)):
 z=[(a,b) for a,b in zip(o7,e7) if a['family']==fam]
 print(fam,len(z),round(sum(a['correct'] for a,b in z)/len(z),3),round(sum(b['correct'] for a,b in z)/len(z),3),'W2R',sum(not a['correct'] and b['correct'] for a,b in z),'R2W',sum(a['correct'] and not b['correct'] for a,b in z))
print('\nR2W')
for a,b in zip(o7,e7):
 if a['correct'] and not b['correct']:
  print(a['id'],a['family'],a['language'],a['view'],b['failure'],'gold',pr[a['id']]['gold_response'][:160]);print('O',a['response'][:230]);print('E',b['response'][:230])
print('\nJSON invalid families',collections.Counter((b['family'],b['language']) for b in e7 if b['failure'] in ('invalid_json','wrong_schema')).most_common(15))
print('invalid views',collections.Counter(b['view'] for b in e7 if b['failure'] in ('invalid_json','wrong_schema')))
```