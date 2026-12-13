```python
# Build E2: complete shared MLP update (gate/up/down) at layers 30 and 35 plus the two strongest reproducible down projections (31,17).
for n in list(edited()):drop_edit(n)
e2names=['model.layers.30.mlp.gate_proj.weight','model.layers.30.mlp.up_proj.weight','model.layers.30.mlp.down_proj.weight',
         'model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight','model.layers.35.mlp.down_proj.weight',
         'model.layers.31.mlp.down_proj.weight','model.layers.17.mlp.down_proj.weight']
for n in e2names:
    W=load_original(n).float().clone();delta=torch.zeros_like(W)
    for a in v4:
        B,A,s=factor(a,n);delta.add_(s*(B@A)/3);del B,A
    save_edit(n,W+delta)
    print(n,'delta',round(float(delta.norm()),4),'rel',round(float(delta.norm()/W.norm()),5))
    del W,delta;gc.collect()
json.dump(e2names,open(work+'/e2_names.json','w'))
print('edited',edited())
```