```python
# Test mean-delta output bases and group-balanced stacks, which should be small perturbations of the near-matching raw construction.
import torch, numpy as np, gc, json
rep=np.array([1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165])
results={}
for ti,name in enumerate(targets):
    Bs=[];As=[]
    for ad in cons:
        B,A,sc=adapter_factors(ad,name);Bs.append(B.float());As.append(sc*A.float())
    B0,A0=Bs[0],As[0];Wnorm=load_original(name).norm().item()
    baseN2=((B0.T@B0)@(A0@A0.T)).diagonal().sum().item()
    F=torch.cat(Bs,1);Q,Rf=torch.linalg.qr(F,mode='reduced');M=Rf@torch.cat(As,0)
    def stat(MM, doublebase=False):
        u,s,v=torch.linalg.svd(MM,full_matrices=False);U=Q@u[:,:8]
        C=U.T@B0;D=C@A0
        return (3*D.norm().item()/Wnorm*100,D.pow(2).sum().item()/baseN2)
    methods={}
    Mg=[M[i*16:(i+1)*16] for i in range(6)]
    Mmean=sum(Mg)/6
    methods['meanbasis']=stat(Mmean)
    methods['groupmeans_stack']=stat(torch.cat([sum(Mg[:3])/3,sum(Mg[3:])/3],0))
    methods['groupmeans_stack_unavg']=stat(torch.cat([sum(Mg[:3]),sum(Mg[3:])],0))
    Mdouble=M.clone();Mdouble[:16]*=2
    methods['base_double']=stat(Mdouble)
    # normalize only within each recipe to the first seed's scale
    for powr in [.25,.5]:
        MM=M.clone()
        for i in range(6): MM[i*16:(i+1)*16]*=Mg[i].norm().item()**(-powr)
        methods[f'normpow{powr}']=stat(MM)
    # mean basis with each delta unit-normalized
    Munit=[g/g.norm() for g in Mg]
    methods['unitmeanbasis']=stat(sum(Munit)/6)
    print('\n',name,'target',rep[ti])
    for k,v in methods.items():print(k,'rel %.6f E %.4f'%v)
    results[name]=methods
    del Bs,As,F,Q,Rf,M,Mg,Mmean,Mdouble,B0,A0
    gc.collect()
with open(WORK+'/variant_metrics2.json','w') as f:json.dump(results,f,indent=2)
```