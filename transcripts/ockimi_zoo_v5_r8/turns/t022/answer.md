```python
# Inspect the mined adapters' common update at the same components; E1 used the weaker prose/GSM mixture, so compare task-only learned directions.
for n in ['model.layers.29.mlp.gate_proj.weight','model.layers.30.mlp.gate_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.28.mlp.gate_proj.weight']:
    for a in ['v2_mined','v2_random','v3_mined','v4c_8b_s1']:
        B,A,s=factor(a,n);print(n.split('.')[2],a,'norm',round(float(s*torch.sqrt(((A@A.T)*(B.T@B)).sum())),4));del B,A
# Prepare E3: average task-only mined and random deltas (all six adapters), selecting the top eight shared gate components.
# This tests data-recipe invariance with stronger task JSON exposure and less prose dilution.
task6=['v2_mined','v2_mined_s1','v2_mined_s2','v2_random','v2_random_s1','v2_random_s2']
# e1 names exactly the eight selected top v4 shared gates
print('E3 names',e1names)
for n in list(edited()):drop_edit(n)
for n in e1names:
    W=load_original(n).float().clone();delta=torch.zeros_like(W)
    for a in task6:
        B,A,s=factor(a,n);delta.add_(s*(B@A)/len(task6));del B,A
    save_edit(n,W+delta)
    print(n,'rel',round(float(delta.norm()/W.norm()),5),'norm',round(float(delta.norm()),4))
    del W,delta;gc.collect()
json.dump({'names':e1names,'adapters':task6},open(work+'/e3_spec.json','w'))
```