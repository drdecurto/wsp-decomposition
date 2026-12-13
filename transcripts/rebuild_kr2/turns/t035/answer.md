```python
# Hypothesis: compare memory-safe consensus constructions; avoid materializing or taking SVDs of full large deltas.
import os, json, gc, numpy as np, torch
WORK='$WSP_ROOT/wsp/runs/rebuild_kr2/work'
os.makedirs(WORK,exist_ok=True)
targets=['model.layers.1.mlp.up_proj.weight','model.layers.2.mlp.up_proj.weight','model.layers.17.self_attn.o_proj.weight','model.layers.18.self_attn.o_proj.weight','model.layers.25.self_attn.v_proj.weight','model.layers.29.self_attn.v_proj.weight','model.layers.30.self_attn.v_proj.weight','model.layers.35.mlp.down_proj.weight']
cons=['v2_mined','v2_mined_s1','v2_mined_s2','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
rep=np.array([1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165])
allvar={}
for ti,name in enumerate(targets):
    Bs=[]; As=[]
    for ad in cons:
        B,A,sc=adapter_factors(ad,name)
        Bs.append(B.float()); As.append(sc*A.float())
    B0,A0=Bs[0],As[0]
    Wnorm=load_original(name).norm().item()
    base_norm2=((B0.T@B0)@(A0@A0.T)).diagonal().sum().item()
    F=torch.cat(Bs,1); Q,Rf=torch.linalg.qr(F,mode='reduced'); M=Rf@torch.cat(As,0)
    methods={}
    def projection_stats(U):
        C=U.T@B0
        Dlow=C@A0
        return [3*Dlow.norm().item()/Wnorm*100, Dlow.pow(2).sum().item()/base_norm2]
    for key,MM in [('raw',M),('unitFro',M.clone())]:
        if key=='unitFro':
            for i in range(6): MM[i*16:(i+1)*16]/=MM[i*16:(i+1)*16].norm()
        Um,Sm,Vh=torch.linalg.svd(MM,full_matrices=False)
        methods[key]=projection_stats(Q@Um[:,:8])
    for k in [4,8,12,16]:
        Us=[]
        for B,A in zip(Bs,As):
            Qb,Rb=torch.linalg.qr(B,mode='reduced')
            u,s,v=torch.linalg.svd(Rb@A,full_matrices=False)
            Us.append(Qb@u[:,:k])
        uc,sc,vc=torch.linalg.svd(torch.cat(Us,1),full_matrices=False)
        methods[f'pertop{k}']=projection_stats(uc[:,:8])
    # Mean delta: rank 8 via compact factorization.
    for norm in [False,True]:
        Ds_small=[]
        for B,A in zip(Bs,As):
            scale=1
            if norm:
                n2=((B.T@B)@(A@A.T)).diagonal().sum().item()
                scale=1/np.sqrt(n2)
            Ds_small.append(A*scale)
        Mavg=Rf@(torch.cat(Ds_small,0)/6)
        u,s,v=torch.linalg.svd(Mavg,full_matrices=False)
        methods['avg_rank8_norm'+str(norm)]=[3*s[:8].norm().item()/Wnorm*100,0]
    print(name,'target',rep[ti],flush=True)
    for k,v in methods.items(): print(k,'rel %.6f energy %.4f'%(v[0],v[1]),flush=True)
    allvar[name]=methods
    del Bs,As,F,Q,Rf,M,B0,A0
    gc.collect()
with open(WORK+'/variant_metrics.json','w') as f: json.dump(allvar,f,indent=2)
print('finished')
```