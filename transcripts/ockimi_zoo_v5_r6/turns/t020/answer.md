```python
# Hypothesis: the omitted late MLP input/gating changes, not down_proj alone, carry the output-contract repair.
# Replace the weak candidate with full consensus MLP circuits at layers 34 and 35 plus the two most reproducible earlier writers.
for n in edited(): drop_edit(n)
new_names=[
 'model.layers.31.mlp.down_proj.weight',
 'model.layers.22.mlp.gate_proj.weight',
 'model.layers.34.mlp.up_proj.weight','model.layers.34.mlp.gate_proj.weight','model.layers.34.mlp.down_proj.weight',
 'model.layers.35.mlp.up_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.down_proj.weight']
meta2={}
for n in new_names:
    W=load_original(n); D,S=consensus_delta(n,list(range(13)),16)
    save_edit(n,W+D)
    meta2[n]={'rank':16,'relative_fro':float(torch.linalg.norm(D)/torch.linalg.norm(W)),'consensus_energy16':float(torch.sum(S[:16]**2)/torch.sum(S**2)),
              'seed_cosine':geo[n]['cos_v2seed'],'cross_recipe_cosine':geo[n]['cos_cross']}
    print(n,'relF',round(meta2[n]['relative_fro'],5),'retain',round(meta2[n]['consensus_energy16'],3))
    del W,D
json.dump(meta2,open(work+'/candidate_mlp_circuits_meta.json','w'),indent=2)
shutil.copytree(work+'/edited',work+'/candidate_mlp_circuits',dirs_exist_ok=True)
print('edited count',len(edited()))
with open(work+'/notes.md','a') as f:
    f.write('Candidate 2: consensus rank16 deltas at L31 down; L22 gate; full gate/up/down at L34,L35. Chosen from cross-recipe alignment and common-subspace projection. Dense gold-token TF test next.\n')
```
