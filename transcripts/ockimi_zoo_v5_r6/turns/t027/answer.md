```python
# Probe the training family's leading consensus components for explicit rational/JSON/status features.
lm=load_original('lm_head.weight').float()
for l in [28,30,31,34,35]:
    for p in ['gate_proj','up_proj','o_proj']:
        n=f'model.layers.{l}.mlp.{p}.weight' if p!='o_proj' else f'model.layers.{l}.self_attn.o_proj.weight'
        Qb,U,S,Vh,Qa=consensus_svd(n,list(range(13)))
        # Output-side left singular vectors are in projection output coordinates.
        print('\n',n,'topS',round(float(S[0]),3))
        for k in range(min(2,len(S))):
            u=Qb@U[:,k]
            if p=='o_proj': z=normw*u
            else:
                # gate/up output is intermediate activation space: decode using the corresponding down_proj weights.
                Wd=load_original(f'model.layers.{l}.mlp.down_proj.weight').float()
                z=normw*(Wd.T@u)
            z=z/(torch.linalg.norm(z)+1e-12)
            logits=lm@z
            vals,ix=torch.topk(logits,8); nv,ni=torch.topk(-logits,4)
            print(k,'+',[(tok.decode([int(i)]),round(float(v),2)) for v,i in zip(vals,ix)],'-',[(tok.decode([int(i)]),round(float(v),2)) for v,i in zip(nv,ni)])
            if p!='o_proj':del Wd
        del Qb,U,S,Vh,Qa
del lm;gc.collect()
```
