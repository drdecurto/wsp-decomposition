```python
# Quantify recoverable errors: exact gold answers often appear later in the explanation, and non-string facts break exact matching.
import re
for f in sorted(byfam):
 gs=[g for g in gen if rowmap[g['id']]['family']==f]
 cnt=collections.Counter(g['failure'] for g in gs)
 gold_in_expl=0; gold_any=0; nwrong=0; numeric_facts=0; parsed=0
 for g in gs:
  if g['correct']: continue
  nwrong+=1; r=rowmap[g['id']]; gold=json.loads(r['gold_response']); txt=g['response']
  vals=[str(v) for v in gold['answer'].values()]
  if vals and all(v in txt for v in vals): gold_any+=1
  try:
   obj=json.loads(txt); parsed+=1
   expl=str(obj.get('explanation',''))
   if vals and all(v in expl for v in vals): gold_in_expl+=1
   if any(isinstance(v,(int,float)) for v in obj.get('facts',{}).values()): numeric_facts+=1
  except: pass
 print(f,'n',len(gs),'fails',cnt,'gold anywhere wrong',gold_any,'gold in explanation',gold_in_expl,'numeric facts',numeric_facts)
# concise product/rate/variance cases
for f in ['product','rate','variance']:
 print('\n##',f)
 for g in [x for x in gen if rowmap[x['id']]['family']==f and not x['correct']][:4]:
  r=rowmap[g['id']]
  print(r['language'],r['view'],g['failure'],'P:',r['prompt'][1]['content'].split('\n')[0][:110])
  print('OUT:',g['response'][:480].replace('\n',' ')); print('GOLD:',r['gold_response'][:260])
```