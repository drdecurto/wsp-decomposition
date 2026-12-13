```python
# Replace the failed sparse edit with a targeted null-circuit ablation spanning the consistent late-layer '?'/quote writers; retain only two robust dot writers as controls.
import torch,json,collections,os,shutil
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work'
# Drop every prior tensor first, then apply new edit.
for name in list(edited()):drop_edit(name)
sel_by_layer={
 23:[3155],
 28:[10348],
 31:[9738,10014],
 32:[5485,11105,2538],
 33:[10933,1660,7855],
 34:[8353,1958,10354,6888,320,8553],
 35:[3016,11428,7402,5840,2001,4971,132,4204,11028,7504,4877,4386]
}
for l,ns in sorted(sel_by_layer.items()):
 name=f'model.layers.{l}.mlp.gate_proj.weight';w=load(name);mask=torch.zeros_like(w,dtype=torch.bool)
 for n in ns:mask[n]=True
 delete_entries(name,mask)
print('deleted',deleted_total(),'neurons',sum(map(len,sel_by_layer.values())),'layers',{l:len(ns) for l,ns in sel_by_layer.items()})
json.dump(sel_by_layer,open(WORK+'/candidate_null_dot_neurons.json','w'))
# use original diagnostic 128 tune subset but enrich q cases and correct boundary controls from full panel
rows=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')];byid={r['id']:r for r in rows};gen=[json.loads(x) for x in open(WORK+'/gen_1.jsonl')]
gs=json.load(open(WORK+'/group_splits.json'));tune=set(gs['tune_groups'])
# all q-to-null potential and boundary from tuning, then fill with same broad panel
qg=[]
for g in gen:
 if g['group_id'] not in tune:continue
 r=byid[g['id']];e=json.loads(r['gold_response'])
 if any(v is None for v in e['facts'].values()):qg.append(g)
print('tune missing',len(qg),collections.Counter((g['correct'],g['failure']) for g in qg))
chosen=[g['id'] for g in qg]
for g in gen:
 if len(chosen)>=128:break
 if g['group_id'] in tune and g['id'] not in chosen:chosen.append(g['id'])
json.dump(chosen[:128],open(WORK+'/nulltune_ids.json','w'))
req={'type':'sweep','strengths':[0.5,1.0,1.5,2.0],'problems_file':WORK+'/nulltune_ids.json'}
json.dump(req,open(WORK+'/forward4.json','w'))
print('panel correct',sum(g['correct'] for g in gen if g['id'] in chosen[:128]),'failure counts',collections.Counter(g['failure'] for g in gen if g['id'] in chosen[:128]))
```