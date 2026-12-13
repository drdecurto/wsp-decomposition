```python
# Hypothesis: per-seed normalization or consensus of per-seed top output subspaces gives the report's exact relative norms and higher retained energy.
import json, gc, torch, numpy as np
rep=np.array([1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165])
allvar={}
for ti,name in enumerate(targets):
    Bs=[]; As=[]; Ms=[]
    for ad in cons:
        B,A,sc=adapter_factors(ad,name)
        Bs.append(B.float()); As.append(sc*A.float())
    B0,A0=Bs[0],As[0]
    fullnorm=Wnorm=load_original(name).norm().item()
    bnorm=(B0@A0).norm().item()
    methods={}
    # raw stacked construction, also cache pieces
    F=torch.cat(Bs,1); Q,Rf=torch.linalg.qr(F,mode='reduced'); M=Rf@torch.cat(As,0)
    variants={'raw':M}
    rownorms=[Mi.norm().item() for Mi in [M[i*16:(i+1)*16] for i in range(6)]]
    Mn=M.clone()
    for i,nrm in enumerate(rownorms): Mn[i*16:(i+1)*16]/=nrm
    variants['unitFro']=Mn
    for key,MM in variants.items():
        Um,Sm,Vh=torch.linalg.svd(MM,full_matrices=False)
        U=Q@Um[:,:8]
        D=U@(U.T@B0)@A0
        methods[key]=(3*D.norm().item()/Wnorm*100,(D.pow(2).sum()/(B0@A0).pow(2).sum()).item())
    # Per-seed top-k output subspace stack; equal direction weights
    for k in [4,8,12,16]:
        Us=[]
        for B,A in zip(Bs,As):
            Qb,Rb=torch.linalg.qr(B,mode='reduced')
            u,s,v=torch.linalg.svd(Rb@A,full_matrices=False)
            Us.append(Qb@u[:,:k])
        Ucat=torch.cat(Us,1)
        uc,sc,vc=torch.linalg.svd(Ucat,full_matrices=False)
        U=uc[:,:8]
        D=U@(U.T@B0)@A0
        methods[f'pertop{k}']=(3*D.norm().item()/Wnorm*100,(D.pow(2).sum()/(B0@A0).pow(2).sum()).item())
    # average delta, rank-8 SVD; normalize per-seed first option
    for norm in [False,True]:
        Ds=[B@A for B,A in zip(Bs,As)]
        if norm: Ds=[D/D.norm() for D in Ds]
        Davg=sum(Ds)/6
        u,s,v=torch.linalg.svd(Davg,full_matrices=False)
        D=(u[:,:8]*s[:8])@v[:8]
        methods['avg_rank8_norm'+str(norm)]=(3*D.norm().item()/Wnorm*100,(D.pow(2).sum()/(B0@A0).pow(2).sum()).item())
    print('\n',name,'target',rep[ti])
    for k,v in methods.items(): print(k, 'rel %.6f energy %.4f'%(v[0],v[1]))
    allvar[name]=methods
    del Bs,As,F,Q,Rf,M,Mn,Ds,Davg,B0,A0
    gc.collect()
with open(WORK+'/variant_metrics.json','w') as f: json.dump(allvar,f,indent=2)
```