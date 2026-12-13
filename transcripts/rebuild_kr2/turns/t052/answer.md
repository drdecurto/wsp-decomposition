```python
# Compare the six-seed full stack, recipe-group means, and selected-seed stacks using the corrected compact algebra and float64 arithmetic.
import torch, numpy as np, gc, json, itertools
torch.set_num_threads(4)
rep=np.array([1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165])
allr={}
for ti,name in enumerate(targets):
    comps=[]; Bs=[];As=[]
    for ad in cons:
        B,A,scale=adapter_factors(ad,name);B=B.double();A=(scale*A.float()).double();Bs.append(B);As.append(A)
        q,r=torch.linalg.qr(B,mode='reduced');u,s,v=torch.linalg.svd(r@A,full_matrices=False)
        comps.append((q@u)*s)
    B0,A0=Bs[0],As[0];wn=load_original(name).norm().item()
    baseN2=torch.linalg.norm(B0@A0).item()**2
    methods={}
    def stat_for_stack(indices, weights=None, mean_first=False):
        mats=[]
        for j,i in enumerate(indices):
            C=comps[i]
            if weights is not None:C=C*weights[j]
            mats.append(C)
        Ucat=torch.cat(mats,1)
        u,s,v=torch.linalg.svd(Ucat,full_matrices=False);U=u[:,:8]
        D=3*U@(U.T@B0)@A0
        return [D.norm().item()/wn*100,D.pow(2).sum().item()/baseN2]
    methods['six']=stat_for_stack(range(6))
    methods['three_mined']=stat_for_stack(range(3))
    methods['three_mixed']=stat_for_stack(range(3,6))
    methods['groupmeans']=stat_for_stack([0,1],weights=None) if False else None
    # Construct each three-seed mean delta in compact form and stack the two recipe means.
    means=[]
    for inds in [range(3),range(3,6)]:
        F=torch.cat([Bs[i] for i in inds],1);R=torch.cat([As[i] for i in inds],0)/3
        q,r=torch.linalg.qr(F,mode='reduced');u,s,v=torch.linalg.svd(r@R,full_matrices=False)
        means.append((q@u)*s)
    Ucat=torch.cat(means,1);u,s,v=torch.linalg.svd(Ucat,full_matrices=False);U=u[:,:8]
    D=3*U@(U.T@B0)@A0
    methods['groupmeans']=[D.norm().item()/wn*100,D.pow(2).sum().item()/baseN2]
    print('\n',name,'target',rep[ti],flush=True)
    for k,v in methods.items():
        if v is not None:print(k,'rel %.6f E %.3f'%tuple(v),flush=True)
    allr[name]=methods
    del comps,Bs,As,B0,A0,Ucat,u,s,v,U,D,means
    gc.collect()
with open(WORK+'/corrected_variants.json','w') as f:json.dump(allr,f,indent=2)
```