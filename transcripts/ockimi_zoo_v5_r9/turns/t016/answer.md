```python
# Refine the hypothesis: formatting is driven by late gate/up/down MLP pathways, so replace diffuse output-only edits with a compact late-MLP block.
for n in list(edited()): drop_edit(n)
# Complete MLP LoRA circuits in layers 29,30 and output projections in 34,35 = 8 tensors.
mlp_names=[]
for l in [29,30]:
    mlp_names += [f'model.layers.{l}.mlp.{p}.weight' for p in ['gate_proj','up_proj','down_proj']]
for l in [34,35]:
    mlp_names += [f'model.layers.{l}.mlp.down_proj.weight']
meta3={}
for n in mlp_names:
    o=load_original(n); d=adapter_delta('v4c_8b_s1',n).float()
    save_edit(n,o+d)
    meta3[n]={'rank':16,'delta_norm':float(d.norm()),'original_norm':float(o.norm()),'relative_norm':float(d.norm()/o.norm())}
    del o,d
json.dump(meta3,open(f'{work}/candidate3_meta.json','w'),indent=2)
shutil.copytree(f'{work}/edited',f'{work}/candidate3',dirs_exist_ok=True)
print(json.dumps(meta3,indent=2))
# Summarize dose response compactly in notes.
with open(f'{work}/notes.md','a') as f:
    f.write('\nPass 4 coherent output projection sweep: -4/-2/2/3/4 accuracies 18/17/18/19/19 of 128 vs original 17; max net +2, weak. No evidence this sparse output-only block is sufficient.\n')
    f.write('Candidate3: v4c_s1 full MLP gate/up/down layers29,30 plus down layers34,35 (8 rank16 tensors).\n')
print('saved',edited())
```