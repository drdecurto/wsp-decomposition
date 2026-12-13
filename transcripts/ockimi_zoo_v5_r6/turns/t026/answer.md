```python
# Mechanistic readout of the shared down_proj directions: which vocabulary logits does each late residual writer promote?
# This uses weight geometry only (no network execution).
# Compute top consensus SVD components and their logit-lens profiles.
lm=load_original('lm_head.weight').float()
normw=load_original('model.norm.weight').float()
print('lm',lm.shape,'norm',normw.shape)
# helpful token lookup
probe_strings=['{','{"','"status"','"answer"','"facts"','"explanation"','solved','needs_clarification','infeasible','unbounded','null','/','"',':','}',',','The result follows',' = ','0.','?']
probe_ids={}
for s in probe_strings:
    ids=tok.encode(s,add_special_tokens=False).ids
    probe_ids[s]=ids
print('probe tokenizations',probe_ids)
readout={}
for l in [14,17,22,28,30,31,34,35]:
    n=f'model.layers.{l}.mlp.down_proj.weight'
    Qb,U,S,Vh,Qa=consensus_svd(n,list(range(13)))
    print('\nLAYER',l,'S',S[:4].tolist())
    for k in range(2):
        u=Qb@U[:,k]
        z=normw*u
        z=z/(torch.linalg.norm(z)+1e-12)
        logits=lm@z
        vals,ix=torch.topk(logits,12)
        negvals,negix=torch.topk(-logits,5)
        print(' component',k,'top+',[(tok.decode([int(i)]),round(float(v),3)) for v,i in zip(vals,ix)])
        print(' top-',[(tok.decode([int(i)]),round(float(v),3)) for v,i in zip(negvals,negix)])
        readout[f'{l}:{k}']={'top_ids':ix.tolist(),'top_vals':vals.tolist()}
    del Qb,U,S,Vh,Qa,u,z,logits
json.dump(readout,open(work+'/logitlens.json','w'))
del lm
gc.collect()
```
