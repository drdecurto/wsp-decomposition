```python
# Apply a sparse, evidence-ranked late-layer ablation: delete whole gate rows for neurons that directly write '.' over '/' and '?' over null.
import json,torch,os,numpy as np,collections
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work'
cand=json.load(open(WORK+'/candidate_neurons.json'))
sel=cand['dot']+cand['q']
bylayer=collections.defaultdict(list)
for l,n in sel:bylayer[l].append(n)
for l,ns in sorted(bylayer.items()):
 name=f'model.layers.{l}.mlp.gate_proj.weight'
 w=load(name).clone();mask=torch.zeros_like(w,dtype=torch.bool)
 for n in ns:mask[n,:]=True
 delete_entries(name,mask)
 print('deleted layer',l,'neurons',ns,'entries',len(ns)*w.shape[1])
print('total',deleted_total(),'edited',edited())
# backup exact edit tensors
backup=WORK+'/candidate_18';os.makedirs(backup,exist_ok=True)
for name in edited():torch.save(load(name),backup+'/'+name.replace('/','_')+'.pt')
json.dump(sel,open(WORK+'/candidate_18_neurons.json','w'))
# 128 tuning-only problems: all 64 original wrong-answer/wrong-facts where possible, plus correct controls and other failures.
rows=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')];byid={r['id']:r for r in rows};gen=[json.loads(x) for x in open(WORK+'/gen_1.jsonl')]
gs=json.load(open(WORK+'/group_splits.json'));tune=set(gs['tune_groups'])
tunegen=[g for g in gen if g['group_id'] in tune]
# prioritize wrong answers/facts but preserve 20 correct controls; fill with remaining statuses
chosen=[];counts=collections.Counter()
for cat,target in [('wrong_answer',48),('wrong_facts',24),('wrong_status',12),('correct',20),('cut_at_max_tokens',4),('invalid_json',2)]:
 for g in tunegen:
  if g['failure']==cat and counts[cat]<target and g['id'] not in chosen:chosen.append(g['id']);counts[cat]+=1
for g in tunegen:
 if len(chosen)>=128:break
 if g['id'] not in chosen:chosen.append(g['id'])
chosen=chosen[:128]
json.dump(chosen,open(WORK+'/tune128_ids.json','w'))
print('tune128',len(chosen),counts,'correct controls',sum(g['correct'] for g in tunegen if g['id'] in chosen))
req={'type':'sweep','strengths':[0.25,0.5,1.0,2.0],'problems_file':WORK+'/tune128_ids.json'}
json.dump(req,open(WORK+'/forward3.json','w'))
```