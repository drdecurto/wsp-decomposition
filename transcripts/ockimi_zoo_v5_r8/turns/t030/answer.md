```python
# Restore the only causally supported family (task-only gate directions), but compare a late/early split and save the best candidate at its effective dose.
for n in list(edited()):drop_edit(n)
# E6 late four gates at 4x plus earlier four gates at 2x: test whether broad shallow gates dilute the late mechanism.
late=['model.layers.29.mlp.gate_proj.weight','model.layers.30.mlp.gate_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.28.mlp.gate_proj.weight']
early=['model.layers.22.mlp.gate_proj.weight','model.layers.23.mlp.gate_proj.weight','model.layers.25.mlp.gate_proj.weight','model.layers.27.mlp.gate_proj.weight']
e6names=late+early
for n in e6names:
    W=load_original(n).float().clone();delta=torch.zeros_like(W)
    for a in task6:
        B,A,s=factor(a,n);delta.add_(s*(B@A)/6);del B,A
    dose=4.0 if n in late else 2.0
    save_edit(n,W+dose*delta)
    print(n,'dose',dose,'base_rel',round(float(delta.norm()/W.norm()),5))
    del W,delta;gc.collect()
json.dump({'late':late,'early':early,'late_dose':4,'early_dose':2,'adapters':task6},open(work+'/e6_spec.json','w'))
# Save separate pure E3a4 full tensors as final fallback by rebuilding later from spec.
with open(work+'/notes.md','a') as f:f.write('\nE4 gates+o_proj failed (a4 -3.9pp, JSON errors); E5 gates+up/down failed (-1.6pp at4). E6 late gates 4x and early gates2x next.\n')
```