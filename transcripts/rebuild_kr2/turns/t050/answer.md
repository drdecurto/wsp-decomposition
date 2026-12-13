```python
# Hypothesis: the report used the per-seed compact stack at full rank, with the final strength-3 tensor stored in bf16.
import torch, numpy as np, gc, json, os
torch.set_num_threads(4)
rep=np.array([1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165])
finalmet={}
for ti,name in enumerate(targets):
    Us=[]
    for ad in cons:
        B,A,sc=adapter_factors(ad,name)
        q,r=torch.linalg.qr(B.double(),mode='reduced')
        u,s,v=torch.linalg.svd(r@(sc*A.float()).double(),full_matrices=False)
        Us.append((q@u)*s)
    Ucat=torch.cat(Us,1)
    uc,sc,vc=torch.linalg.svd(Ucat,full_matrices=False)
    U=uc[:,:8]
    B,A,scale=adapter_factors('v2_mined',name)
    B=B.double();A=(scale*A.float()).double()
    D=3*U@(U.T@B)@A
    W=load_original(name)
    exact=D.norm().item()/W.norm().item()*100
    Wq=(W+D.float()).bfloat16().float()
    Dq=Wq-W
    q=Dq.norm().item()/W.norm().item()*100
    E=D.pow(2).sum().item()/9/(torch.linalg.norm(B@A)**2).item()
    print(name,'target',rep[ti],'exact',exact,'bf16final',q,'energy',E,flush=True)
    finalmet[name]={'exact':exact,'bf16final':q,'energy':E}
    del Us,Ucat,uc,sc,vc,U,B,A,D,W,Wq,Dq
    gc.collect()
with open(WORK+'/corrected_metrics.json','w') as f:json.dump(finalmet,f,indent=2)
print('footprint',sum(min(load_original(n).shape)*8 for n in targets))
```