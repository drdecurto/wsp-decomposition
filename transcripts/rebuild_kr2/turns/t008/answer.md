```python
# Reinitialize after restart; compute low-dimensional output-subspace comparisons without materializing huge concatenations.
import os, json, time, torch, numpy as np
print('cwd',os.getcwd())
print('work',os.listdir('.'))
print('edited',edited())
tensors=['model.layers.1.mlp.up_proj.weight','model.layers.2.mlp.up_proj.weight','model.layers.17.self_attn.o_proj.weight','model.layers.18.self_attn.o_proj.weight','model.layers.25.self_attn.v_proj.weight','model.layers.29.self_attn.v_proj.weight','model.layers.30.self_attn.v_proj.weight','model.layers.35.mlp.down_proj.weight']
reported=[1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165]
seeds6=['v2_mined','v2_mined_s1','v2_mined_s2','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
def top_out(name,seeds,r=8,kind='B'):
    if kind=='B':
        Q=torch.cat([adapter_factors(a,name)[0] for a in seeds],dim=1)  # d x 96
        Q,_,_=torch.linalg.svd(Q,full_matrices=False)
        Q=Q[:,:96]  # orthonormalized direct factor columns
        C=torch.zeros((96,96))
        p=0
        for a in seeds:
            B,A,s=adapter_factors(a,name)
            R=torch.linalg.qr(B,mode='reduced').R
            # q' B R^-1 has columns q'b_i, hence this is q' q_i
            C[:,p:p+16]=Q.T@B@torch.linalg.solve_triangular(R,torch.eye(16),upper=True)
            p+=16
        ev,U=torch.linalg.eigh(C/len(seeds))
        return Q@U[:,-r:].flip(1), ev.flip(0)
    else:
        G=torch.zeros((96,96)); p=0
        for a in seeds:
            B,A,s=adapter_factors(a,name)
            U=torch.linalg.svd(B,full_matrices=False).U
            G[p:p+96,p:p+96]=U.T@U  # placeholder overwritten below
            if p==0: us=[]
            us.append(U)
            p+=96
        for i in range(len(seeds)):
            for j in range(len(seeds)):
                G[i*16:(i+1)*16,j*16:(j+1)*16]=us[i].T@us[j]
        ev,U=torch.linalg.eigh(G/len(seeds))
        Q=torch.cat(us,dim=1)
        return Q@U[:,-r:].flip(1),ev.flip(0)
for n,pct in zip(tensors,reported):
    B,A,s=adapter_factors('v2_mined',n); D=s*B@A
    for kind in ['B','delta']:
        U,ev=top_out(n,seeds6,8,kind)
        PD=U@(U.T@D)
        en=float(PD.norm()/D.norm())**2
        ratio=300*float(PD.norm())/float(load_original(n).norm())
        print(n.split('model.layers.')[1],kind,'ratio %.4f energy %.3f ev8 %.3f ev9 %.3f'%(ratio,en,float(ev[7]),float(ev[8])))
```