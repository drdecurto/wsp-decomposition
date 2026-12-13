```python
# Hypothesis: gold-versus-base completions on the same prompt reveal where residual trajectories diverge; prepare paired teacher-forced probes isolating reasoning/format errors.
chosen=[]
for f in ['rate','energy','mean','product','variance','affine']:
    cand=[g for g in gen if g['family']==f and g['failure']=='wrong_answer' and g['language'] in ['en','es','de','fr'] and len(g['response'])<800]
    if cand: chosen.append(cand[0])
# Add multilingual energy/variance cases if slots permit, max 8 prompts.
for f,lang in [('energy','pt'),('variance','de')]:
    cand=[g for g in gen if g['family']==f and g['failure']=='wrong_answer' and g['language']==lang and len(g['response'])<800]
    if cand and len(chosen)<8:chosen.append(cand[0])
items=[]
for g in chosen[:8]:
    items.append({'id':g['id'],'completion':'gold'})
    items.append({'id':g['id'],'completion':g['response']})
json.dump(items,open(work+'/tf_items.json','w'))
print('pairs',len(chosen[:8]),'texts',len(items))
for g in chosen[:8]:print(g['id'],g['family'],g['language'],len(g['response']))
```