```python
# Replace the inactive late-only edit with a denser stack of the two most consistent mined MLP projections.
for n in edited(): drop_edit(n)
# Four gate + four up projections in late layers, still only 8 tensors, mean of three seeds.
chosen=[]
for l in [32,33,34,35]:
    for p in ['gate_proj','up_proj']:
        chosen.append(f'model.layers.{l}.mlp.{p}.weight')
info=[]
for name in chosen:
    orig=load_original(name).float()
    delta=sum(adapter_delta(a,name).float() for a in ['v2_mined','v2_mined_s1','v2_mined_s2'])/3
    save_edit(name,orig+delta)
    sv=torch.linalg.svdvals(delta)
    info.append((name,int((sv>sv[0]*1e-6).sum()),float(delta.norm()/orig.norm()),float(delta.norm())))
json.dump(info,open(work+'/candidate2_info.json','w'),indent=2)
print(pd.DataFrame(info,columns=['name','rank','rel','norm']).round(6).to_string(index=False))
with open(work+'/notes.md','a') as f:
    f.write('\nSweep candidate1 layers28-35 down_proj on dev128: strengths .5/1 both 10.94% (0 net), 2x 11.72% (+1 only), 4x 7.81% (-4 net, many invalid JSON). Late residual-write pathway alone is not main repair.\n')
    f.write('Candidate2: layers32-35 gate+up full LoRA mean of v2_mined seeds, 8 tensors. Next full panel512 paired test to assess whether MLP pathways are useful at all.\n')
print('saved',edited())
```