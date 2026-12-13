```python
# Recompute the eight raw-consensus norms after rounding the final edited tensors to bf16, then cast back to float32.
import torch, numpy as np, gc, json
rep=np.array([1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165])
quant=[]
for ti,name in enumerate(targets):
    Bs=[];As=[]
    for ad in cons:
        B,A,sc=adapter_factors(ad,name);Bs.append(B.float());As.append(sc*A.float())
    B0,A0=Bs[0],As[0]
    F=torch.cat(Bs,1);Q,Rf=torch.linalg.qr(F,mode='reduced');M=Rf@torch.cat(As,0)
    u,s,v=torch.linalg.svd(M,full_matrices=False);U=Q@u[:,:8]
    D=3*U@(U.T@B0)@A0
    W=load_original(name)
    exact=D.norm().item()/W.norm().item()*100
    Wq=(W+D).to(torch.bfloat16).float()
    Dq=Wq-W
    q=Dq.norm().item()/W.norm().item()*100
    # Delta alone quantized
    Dqa=3*(U@(U.T@B0)@A0).to(torch.bfloat16).float()
    qa=Dqa.norm().item()/W.norm().item()*100
    print(name,'target',rep[ti],'exact',exact,'Wbf16',q,'Dbf16',qa,'rankq',torch.linalg.matrix_rank(Dq).item())
    quant.append({'exact':exact,'Wbf16':q,'Dbf16':qa})
    del Bs,As,F,Q,Rf,M,u,s,v,U,D,W,Wq,Dq,Dqa,B0,A0
    gc.collect()
with open(WORK+'/quant_metrics.json','w') as f:json.dump(quant,f,indent=2)
```