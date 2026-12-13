```python
# Restrict per-token causal localization to 16 representative failed prompts with gold completions.
sel=[]
for f in ['rate','product','affine','energy','mean','variance']:
 gs=[g for g in fail_by_fam[f] if g['failure']=='wrong_answer']
 if gs: sel.append({'id':gs[0]['id'],'completion':'gold'})
for f in ['rate','product','affine','energy','mean','variance']:
 gs=[g for g in fail_by_fam[f] if g['failure'] in ('wrong_facts','wrong_status')]
 if gs: sel.append({'id':gs[0]['id'],'completion':'gold'})
sel=sel[:16]
json.dump(sel,open('tf16.json','w'))
print(len(sel),[(rowmap[x['id']]['family'],rowmap[x['id']]['view']) for x in sel])
```