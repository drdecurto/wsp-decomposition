```python
# Candidate 4: test the missing numerical-attention pathway, not another MLP-only dose.
# Layer 30 has the most data-selection-specific q/k/gate changes; use all seven projections there, plus the final head-mixing o_proj.
# Exact rank-4 truncations of one v4 seed avoid the cross-seed cancellation and full-rank numerical noise of earlier candidates.
for n in edited(): drop_edit(n)
def lora_trunc(adapter,name,rank=4):
    B,A,scale=adapter_factors(adapter,name)
    B=torch.as_tensor(B).float(); A=torch.as_tensor(A).float()
    qb,rb=torch.linalg.qr(B,mode='reduced'); qa,ra=torch.linalg.qr(A.T,mode='reduced')
    u,s,vt=torch.linalg.svd(rb@ra.T,full_matrices=False)
    return scale*(qb@u[:,:rank])@torch.diag(s[:rank])@(vt[:rank]@qa.T),s
sel4=[(30,p) for p in parts]+[(35,'self_attn.o_proj')]
meta4=[]
for l,p in sel4:
    n=f'model.layers.{l}.{p}.weight'; d,sv=lora_trunc('v4c_8b_s1',n,4); o=load_original(n)
    save_edit(n,o+d)
    meta4.append({'name':n,'rank':4,'delta_norm':float(d.norm()),'orig_norm':float(o.norm()),'relative':float(d.norm()/o.norm()),'singular_energy_retained':float((sv[:4]**2).sum()/(sv**2).sum())})
print(json.dumps(meta4,indent=2)); open('candidate4_meta.json','w').write(json.dumps(meta4,indent=2))
with open('notes.md','a') as f:
    f.write('\nCandidate3 v4 seed1 layer35 MLP all rank16: sweep .5/1/2/3/4 accuracies .1484/.1406/.1406/.1406/.1328 vs .1484 original; rejected. Formatting-only late MLP insufficient.\n')
    f.write('Candidate4 v4 seed1 rank4 all seven layer30 q/k/v/o+MLP plus layer35 o_proj; targets numerical attention and data-specific layer30 changes.\n')
print('tensors',len(edited()))
```