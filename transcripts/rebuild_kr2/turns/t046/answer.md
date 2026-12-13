```python
# Test whether each adapter was truncated to its leading components before the six-seed output-subspace consensus.
import torch, numpy as np, gc, json
torch.set_num_threads(4)
rep=np.array([1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165])
results={}
for ti,name in enumerate(targets):
    comps=[]
    Bs=[];As=[]
    for ad in cons:
        B,A,sc=adapter_factors(ad,name);B=B.float();A=sc*A.float();Bs.append(B);As.append(A)
        Qb,Rb=torch.linalg.qr(B.double(),mode='reduced')
        u,s,v=torch.linalg.svd((Rb@A.double()),full_matrices=False)
        comps.append((Qb@u,s))
    B0,A0=Bs[0].double(),As[0].double();Wnorm=load_original(name).norm().item()
    baseN2=((B0.T@B0)@(A0@A0.T)).diagonal().sum().item()
    methods={}
    for k in [1,2,4,6,8,10,12,14,16]:
        Ucat=torch.cat([u[:,:k]*s[:k] for u,s in comps],dim=1)
        uc,sc,vc=torch.linalg.svd(Ucat,full_matrices=False)
        U=uc[:,:8]
        D=U@(U.T@B0)@A0
        methods[str(k)]=[3*D.norm().item()/Wnorm*100,D.pow(2).sum().item()/baseN2]
    print(name,'target',rep[ti],flush=True)
    print(' '.join(f'k{k}: {v[0]:.5f}/{v[1]*100:.2f}%' for k,v in methods.items()),flush=True)
    results[name]=methods
    del comps,Bs,As,B0,A0,Ucat,uc,sc,vc,U,D
    gc.collect()
with open(WORK+'/truncated_consensus.json','w') as f:json.dump(results,f,indent=2)
```