```python
# Preserve the old experiment, then install a small decimal-selector ablation chosen from direct deletion effects.
import shutil, os, json, torch
W='$WSP_ROOT/wsp/runs/ockimi_del_v5/work'
if os.path.exists(W+'/edited') and not os.path.exists(W+'/old18'):
    shutil.copytree(W+'/edited',W+'/old18')
# Remove prior edits through public API
for name in list(edited()): drop_edit(name)
# Top candidates, including the previously mis-signed L35n11428, plus selective late neurons.
new_neurons={33:[6972],34:[658],35:[11428,6253,10596,5650]}
for l,ns in new_neurons.items():
    name=f'model.layers.{l}.mlp.gate_proj.weight'
    t=load_original(name).clone(); mask=torch.zeros_like(t,dtype=torch.bool)
    for n in ns: mask[n,:]=True
    delete_entries(name,mask)
print('deleted',deleted_total(),'edited',edited())
json.dump(new_neurons,open(W+'/decimal6_neurons.json','w'))
# tune set: baseline decimal-equivalent failures + baseline correct nonintegral affine/rate + wrong arithmetic controls
cand2=[]
for r in g1:
    z=dec_equiv_info(r)
    if z: cand2.append((r,z))
# use up to 32 failures (all families/languages), plus 32 baseline correct, plus 32 other wrong answers
fail=[r for r,z in cand2][:40]
correct=[r for r in g1 if r['correct'] and r['family'] in ['affine','rate']][:32]
other=[r for r in g1 if r['failure']=='wrong_answer' and r not in fail and r['family'] in ['affine','rate','mean','energy']][:40]
# ensure no duplicate ids and cap 112
seen=set(); tune=[]
for r in fail+correct+other:
    if r['id'] not in seen: tune.append(r);seen.add(r['id'])
ids=[r['id'] for r in tune[:112]]
json.dump(ids,open(W+'/decimal_tune_ids.json','w'))
print('tune',len(ids),Counter(byid[i]['family'] for i in ids),Counter(byid[i]['language'] for i in ids))
print('baseline correct',sum(next(x for x in g1 if x['id']==i)['correct'] for i in ids))
```