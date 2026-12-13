```python
# Correct gate/up logit-lens readout: down_proj maps intermediate (12288) to residual (4096).
lm=load_original('lm_head.weight').float()
for l in [31,34,35]:
    for p in ['gate_proj','up_proj']:
        n=f'model.layers.{l}.mlp.{p}.weight'
        Qb,U,S,Vh,Qa=consensus_svd(n,list(range(13)))
        Wd=load_original(f'model.layers.{l}.mlp.down_proj.weight').float()
        print('\n',n,'topS',round(float(S[0]),3))
        for k in range(2):
            u=Qb@U[:,k]
            z=normw*(Wd@u)
            z=z/(torch.linalg.norm(z)+1e-12)
            logits=lm@z
            vals,ix=torch.topk(logits,8); nv,ni=torch.topk(-logits,4)
            print(k,'+',[(tok.decode([int(i)]),round(float(v),2)) for v,i in zip(vals,ix)],'-',[(tok.decode([int(i)]),round(float(v),2)) for v,i in zip(nv,ni)])
        del Qb,U,S,Vh,Qa,Wd
del lm;gc.collect()
```
