```python
# Build candidate 3 from the strongest cross-data shared component (layer-35 up/gate/down) in one independently trained v4 seed.
# These three tensors are the largest recipe-aligned late-MLP changes; preserve the original weights for exact rollback/comparison.
for n in edited(): drop_edit(n)
sel=[(35,'mlp.gate_proj'),(35,'mlp.up_proj'),(35,'mlp.down_proj')]
meta3=[]
for l,p in sel:
    n=f'model.layers.{l}.{p}.weight'; d=adapter_delta('v4c_8b_s1',n).float(); o=load_original(n)
    save_edit(n,o+d)
    u,s,v=torch.linalg.svd(d,full_matrices=False)
    meta3.append({'name':n,'rank':int((s>1e-8).sum()),'delta_norm':float(d.norm()),'orig_norm':float(o.norm()),'relative':float(d.norm()/o.norm()),'top4_energy':float((s[:4]**2).sum()/(s**2).sum())})
print(json.dumps(meta3,indent=2)); print('edited',edited())
open('candidate3_meta.json','w').write(json.dumps(meta3,indent=2))
```