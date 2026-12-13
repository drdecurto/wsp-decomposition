```python
# E5: replace weak early gates with late up/down components that complement the gate pathway, keeping the validated four-gate core; avoid attention output edits.
for n in list(edited()):drop_edit(n)
e5names=['model.layers.29.mlp.gate_proj.weight','model.layers.30.mlp.gate_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.28.mlp.gate_proj.weight',
         'model.layers.34.mlp.up_proj.weight','model.layers.35.mlp.up_proj.weight','model.layers.35.mlp.down_proj.weight','model.layers.31.mlp.down_proj.weight']
for n in e5names:
    W=load_original(n).float().clone();delta=torch.zeros_like(W)
    for a in task6:
        B,A,s=factor(a,n);delta.add_(s*(B@A)/6);del B,A
    save_edit(n,W+delta);print(n,round(float(delta.norm()/W.norm()),5));del W,delta;gc.collect()
json.dump({'names':e5names,'adapters':task6},open(work+'/e5_spec.json','w'))
# Prepare untouched-group confirmation sample now; same 512 cap, balanced by view.
conf=[r for r in pr if r['group_id'] in conf_groups]
rng=np.random.default_rng(919); confsel=[]
for v in ['base','paraphrase','distractor','counterfactual','boundary','context_academic','context_business','expansion']:
    vv=[r for r in conf if r['view']==v];rng.shuffle(vv);confsel.extend(vv[:64])
json.dump([r['id'] for r in confsel],open(work+'/conf512.json','w'))
print('conf',len(confsel),len(set(r['group_id'] for r in confsel)),collections.Counter(r['family'] for r in confsel))
```