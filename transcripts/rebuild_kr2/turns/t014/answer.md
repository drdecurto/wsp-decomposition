```python
# Memory-safe projector consensus via the 96x96 cross-Gram of six orthonormalized adapter output bases.
import os, torch, numpy as np, json, time
print('memory/status',os.getcwd(),os.listdir('.'))
tensors=['model.layers.1.mlp.up_proj.weight','model.layers.2.mlp.up_proj.weight','model.layers.17.self_attn.o_proj.weight','model.layers.18.self_attn.o_proj.weight','model.layers.25.self_attn.v_proj.weight','model.layers.29.self_attn.v_proj.weight','model.layers.30.self_attn.v_proj.weight','model.layers.35.mlp.down_proj.weight']
reported=[1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165]
seeds6=['v2_mined','v2_mined_s1','v2_mined_s2','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
def cons(name,r=8,use_svd=False):
    qs=[]
    for a in seeds6:
        B,A,s=adapter_factors(a,name)
        qs.append(torch.linalg.svd(B,full_matrices=False).U if use_svd else torch.linalg.qr(B,mode='reduced').Q)
    G=torch.zeros((96,96))
    for i in range(6):
        for j in range(6):
            G[16*i:16*(i+1),16*j:16*(j+1)]=qs[i].T@qs[j]
    ev,V=torch.linalg.eigh(G/6)
    ix=torch.arange(95,95-r,-1)
    U=torch.cat(qs,dim=1)@V[:,ix]/ev[ix].sqrt()
    # since eigvec of P has coefficient V/sqrt(eigenvalue); orthonormal
    return U,ev.flip(0),qs,V,ix
for n,pct in zip(tensors,reported):
    B,A,s=adapter_factors('v2_mined',n)
    U,ev,qs,V,ix=cons(n)
    core=s*(U.T@B)@A
    ratio=300*float(core.norm())/float(load_original(n).norm())
    energy=float(core.norm()/(s*(B@A)).norm())**2
    print(n.split('model.layers.')[1],'ratio %.4f energy %.3f ev8 %.3f ev9 %.3f orthoerr %.1e'%(ratio,energy,float(ev[7]),float(ev[8]),float((U.T@U-torch.eye(8)).abs().max())))
```