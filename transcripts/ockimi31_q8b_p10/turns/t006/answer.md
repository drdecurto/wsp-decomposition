```python
# Diagnose baseline errors by family and compare generations with exact gold responses.
gen=[json.loads(x) for x in open('gen_1.jsonl')]
print(gen[0].keys()); print(json.dumps(gen[0],ensure_ascii=False)[:2000])
rowmap={r['id']:r for r in rows}
print('accuracy family')
for f in sorted(byfam):
 gs=[g for g in gen if rowmap[g['id']]['family']==f]
 print(f,len(gs),np.mean([g.get('correct',False) for g in gs]),collections.Counter(k for g in gs for k,v in g.get('failures',{}).items() if v) if gs and isinstance(gs[0].get('failures'),dict) else '')
# print concise examples per family: prompt and generated/gold
for f in sorted(byfam):
 print('\n###',f)
 for g in [x for x in gen if rowmap[x['id']]['family']==f and not x.get('correct')][:3]:
  r=rowmap[g['id']]
  text=g.get('text') or g.get('completion') or g.get('response')
  print(r['language'],r['view'],'grade', {k:g[k] for k in g if k not in ['text','completion','response','prompt']})
  print('P',r['prompt'][1]['content'][:160].replace('\n',' | '))
  print('G',str(text)[:650].replace('\n',' '));print('REF',r['gold_response'][:450])
```